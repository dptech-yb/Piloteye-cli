"""Read the same immutable CSV uploads as the UniLab file picker."""

from __future__ import annotations

import hashlib
import os
import re
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path
from typing import Any

from .errors import DataCoreCliError
from .transport import DataCoreTransport

UPLOADS = "/api/ingest/big-device-uploads"
BEIJING = timezone(timedelta(hours=8))
Result = tuple[str, dict[str, Any], list[dict[str, Any]]]


def _number(value: Any, label: str, minimum: int, maximum: int = 2**63 - 1) -> int:
    if type(value) is not int or not minimum <= value <= maximum:
        raise DataCoreCliError(f"{label} 应为 {minimum}–{maximum} 的整数", code="invalid_argument")
    return value


def _bound(value: str, *, end: bool) -> datetime:
    # The API silently drops invalid time bounds. Reject them before a broad query.
    try:
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
            day = date.fromisoformat(value) + timedelta(days=int(end))
            dt = datetime.combine(day, time.min, tzinfo=BEIJING)
        else:
            dt = datetime.fromisoformat(value[:-1] + "+00:00" if value.endswith("Z") else value)
            if dt.tzinfo is None:
                raise ValueError
        return dt.astimezone(timezone.utc)
    except (ValueError, OverflowError) as exc:
        raise DataCoreCliError(
            "请用 YYYY-MM-DD 或带时区的 ISO 时间，如 2026-01-02T08:00:00+08:00",
            code="invalid_time",
        ) from exc


def _filters(params: dict[str, Any]) -> dict[str, Any]:
    query: dict[str, Any] = {}
    for option, key in (("device", "deviceId"), ("filename", "filename")):
        if params.get(option) is not None:
            value = str(params[option]).strip()
            if not value:
                raise DataCoreCliError(f"--{option} 不能为空", code="invalid_argument")
            query[key] = value
    for key in ("start", "end"):
        if params.get(key) is not None:
            query[key] = _bound(str(params[key]), end=key == "end").isoformat()
    if "start" in query and "end" in query and query["start"] >= query["end"]:
        raise DataCoreCliError("起点必须早于结束边界", code="invalid_time")
    return query


def _list(transport: DataCoreTransport, params: dict[str, Any], offset: int, limit: int) -> Result:
    query = _filters(params)
    items = []
    seen = set()
    while True:
        page = transport.get(
            UPLOADS, params={**query, "limit": limit, "offset": offset + len(items)}
        )
        if not isinstance(page, list) or len(page) > limit:
            raise DataCoreCliError("UniLab 文件列表格式异常", code="invalid_response")
        for item in page:
            if not isinstance(item, dict) or type(item.get("id")) is not int:
                raise DataCoreCliError("UniLab 文件缺少上传 ID", code="invalid_response")
            if item["id"] in seen:
                raise DataCoreCliError(
                    "翻页期间回传列表发生变化，请重新查询", code="listing_changed", retryable=True
                )
            seen.add(item["id"])
            # Do not mistake the ingestion preview for all rows or leak sample values in listings.
            meta = {k: v for k, v in item.items() if k != "preview"}
            preview = item.get("preview")
            meta["columns"] = preview.get("columns", []) if isinstance(preview, dict) else []
            items.append(meta)
        more = len(page) == limit
        if not more or not params.get("all"):
            break
    return (
        f"查到 {len(items)} 份 UniLab CSV",
        {
            "items": items,
            "offset": offset,
            "nextOffset": offset + len(items) if more else None,
        },
        [],
    )


def _rows(
    transport: DataCoreTransport, uid: int, offset: int, limit: int, fetch_all: bool
) -> Result:
    rows: list[dict[str, str]] = []
    columns = total = None
    while True:
        start = offset + len(rows)
        page = transport.get(f"{UPLOADS}/{uid}/rows", params={"offset": start, "limit": limit})
        if (
            not isinstance(page, dict)
            or page.get("offset") != start
            or type(page.get("rowCount")) is not int
            or page["rowCount"] < 0
            or not isinstance(page.get("columns"), list)
            or not isinstance(page.get("rows"), list)
            or len(page["rows"]) != min(limit, max(0, page["rowCount"] - start))
            or not all(isinstance(row, dict) for row in page["rows"])
        ):
            raise DataCoreCliError("UniLab 行数或分页位置异常", code="invalid_response")
        if total is not None and (columns != page["columns"] or total != page["rowCount"]):
            raise DataCoreCliError("同一文件各页的列或总行数不一致", code="invalid_response")
        columns, total = page["columns"], page["rowCount"]
        rows.extend(page["rows"])
        more = offset + len(rows) < total
        if not fetch_all or not more:
            break
    return (
        f"UniLab 文件 {uid}，读取 {len(rows)} 行，共 {total} 行",
        {
            "uploadId": uid,
            "columns": columns,
            "rows": rows,
            "rowCount": total,
            "offset": offset,
            "nextOffset": offset + len(rows) if more else None,
        },
        [],
    )


def _download(transport: DataCoreTransport, uid: int, output: str) -> Result:
    if not output:
        raise DataCoreCliError("请指定 --output 文件名", code="invalid_argument")
    path = Path(output).expanduser().absolute()
    raw = transport.get(f"{UPLOADS}/{uid}/download", binary=True)
    content = raw.get("content") if isinstance(raw, dict) else None
    if not isinstance(content, bytes) or not content or not raw.get("contentDisposition"):
        raise DataCoreCliError("未收到 UniLab 文件附件", code="invalid_response")
    digest = hashlib.sha256(content).hexdigest()
    if digest != raw.get("sha256"):
        raise DataCoreCliError("原始 CSV 的 SHA-256 校验失败，未保存", code="checksum_mismatch")
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        # Never overwrite an existing file or follow a symlink at the destination.
        stream = open(path, "xb", opener=lambda name, flags: os.open(name, flags, 0o600))
        try:
            with stream:
                stream.write(content)
        except OSError:
            path.unlink(missing_ok=True)
            raise
    except FileExistsError as exc:
        raise DataCoreCliError("文件已存在，请更换 --output 路径", code="file_exists") from exc
    except OSError as exc:
        raise DataCoreCliError(f"无法保存 CSV：{exc}", code="write_failed") from exc
    artifact = {
        "path": str(path),
        "size": len(content),
        "sha256": digest,
        "contentType": "text/csv",
    }
    return "已校验并保存 UniLab 原始 CSV", {"uploadId": uid, "sha256": digest}, [artifact]


def read_unilab(transport: DataCoreTransport, command: str, params: dict[str, Any]) -> Result:
    try:
        if command == "unilab.devices":
            devices = transport.get("/api/ingest/big-device-upload-devices")
            if not isinstance(devices, list) or not all(isinstance(d, str) for d in devices):
                raise DataCoreCliError("UniLab 设备列表异常", code="invalid_response")
            return f"查到 {len(devices)} 台回传设备", {"devices": devices}, []
        if command not in {"unilab.list", "unilab.rows", "unilab.download"}:
            raise DataCoreCliError(f"未知命令：{command}", code="unknown_command")
        if command == "unilab.download":
            uid = _number(params.get("upload_id"), "--upload-id", 1)
            return _download(transport, uid, params.get("output"))
        offset = _number(params.get("offset", 0), "--offset", 0)
        limit = _number(
            params.get("limit", 100), "--limit", 1, 1000 if command == "unilab.list" else 500
        )
        if command == "unilab.list":
            return _list(transport, params, offset, limit)
        uid = _number(params.get("upload_id"), "--upload-id", 1)
        return _rows(transport, uid, offset, limit, bool(params.get("all")))
    except DataCoreCliError as exc:
        if exc.code in {"authentication_required", "insufficient_scope"}:
            exc.action = (
                "运行 piloteye-data auth login --unilab 授权。如同时使用新威，请加 --neware。"
            )
        elif exc.code == "cli_route_not_allowed":
            exc.action = "当前平台尚未开放 UniLab CLI 接口，请联系管理员升级。"
        elif exc.code == "file_gone":
            exc.action = "平台已找不到原文件，请核对上传 ID 或联系管理员恢复。"
        raise
