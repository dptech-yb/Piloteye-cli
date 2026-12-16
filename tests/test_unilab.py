from __future__ import annotations

import hashlib
import json
import os

import httpx
import pytest

from datacore_cli.errors import DataCoreCliError
from datacore_cli.main import STANDARD_SCOPES, main
from datacore_cli.platform import PlatformEngine

BASE = "/api/ingest/big-device-uploads"


@pytest.fixture
def run(monkeypatch, capsys):
    client = httpx.Client
    monkeypatch.setattr("datacore_cli.main.load_token", lambda _: "synthetic")

    def invoke(handler, *args, status=0):
        monkeypatch.setattr(
            "httpx.Client", lambda **kw: client(transport=httpx.MockTransport(handler), **kw)
        )
        assert main([*args, "--json"] if args[0] == "unilab" else ["--json", *args]) == status
        return json.loads(capsys.readouterr().out)

    return invoke


def test_opt_in_combines_with_neware(run):
    assert "unilab:read" not in STANDARD_SCOPES
    requested = []

    def reject(request):
        requested.append(json.loads(request.content)["scopes"])
        return httpx.Response(
            400, json={"detail": {"code": "invalid_scope", "message": "unilab:read"}}
        )

    out = run(reject, "auth", "login", "--unilab", "--neware", status=2)
    assert out["error"]["code"] == "unilab_unavailable"
    run(reject, "auth", "login", "--unilab", "--install-token-stdin", status=2)
    assert requested == [[*STANDARD_SCOPES, "neware:read", "unilab:read"]]


def test_list_by_device_date_and_filename(run):
    def respond(request):
        assert request.method == "GET"
        if request.url.path.endswith("upload-devices"):
            return httpx.Response(200, json=["lab"])
        assert request.url.path == BASE
        params = dict(request.url.params)
        offset = int(params.pop("offset"))
        assert params == {
            "deviceId": "lab",
            "filename": "a + b.csv",
            "start": "2026-01-01T16:00:00+00:00",
            "end": "2026-01-02T16:00:00+00:00",
            "limit": "1",
        }
        data = [
            {"id": 7, "receiveCount": 2, "preview": {"columns": ["A"], "rows": [{"A": "hide"}]}},
            {"id": 4, "preview": None},
        ]
        return httpx.Response(200, json=data[offset : offset + 1])

    assert run(respond, "unilab", "devices")["data"]["devices"] == ["lab"]
    result = run(
        respond,
        "unilab",
        "list",
        "--device",
        "lab",
        "--filename",
        "a + b.csv",
        "--start",
        "2026-01-02",
        "--end",
        "2026-01-02",
        "--limit",
        "1",
        "--all",
    )
    assert result["data"]["items"] == [
        {"id": 7, "receiveCount": 2, "columns": ["A"]},
        {"id": 4, "columns": []},
    ]
    assert result["data"]["nextOffset"] is None


def test_rows_continue_and_preserve_cells(run):
    request_ids = []
    rows = [{"cell": s} for s in ("001", "002", "", "0", "2.00")]

    def respond(request):
        request_ids.append(request.headers["X-Request-ID"])
        assert request.url.path == BASE + "/10/rows" and request.method == "GET"
        start = int(request.url.params["offset"])
        return httpx.Response(
            200,
            json={
                "columns": ["cell"],
                "offset": start,
                "rowCount": 5,
                "rows": rows[start : start + 2],
            },
        )

    args = ["unilab", "rows", "--upload-id", "10", "--limit", "2"]
    first = run(respond, *args)["data"]
    assert first["nextOffset"] == 2 and first["rows"] == rows[:2]
    rest = run(respond, *args, "--offset", "2", "--all")["data"]
    assert rest["rows"] == rows[2:] and rest["nextOffset"] is None
    assert rest["rowCount"] == 5 and rest["columns"] == ["cell"]
    assert request_ids[1] == request_ids[2]


@pytest.mark.parametrize(
    "command,params",
    [
        ("list", {"start": "2026-01-40"}),
        ("list", {"end": "2026-01-01T00:00:00"}),
        ("list", {"start": "2026-02-01", "end": "2026-01-01"}),
        ("list", {"device": "   "}),
        ("list", {"offset": -1}),
        ("list", {"limit": 1001}),
        ("rows", {"limit": 501, "upload_id": 1}),
        ("download", {"upload_id": 0}),
        ("rows", {"upload_id": "../12"}),
    ],
)
def test_invalid_input_no_request(command, params):
    with pytest.raises(DataCoreCliError):
        PlatformEngine(None).execute("unilab." + command, params)


def test_no_silent_partial_success_or_paging_loop(run):
    out = run(
        lambda _: httpx.Response(200, json=[{"id": 2}]),
        "unilab",
        "list",
        "--all",
        "--limit",
        "1",
        status=2,
    )
    assert out["error"]["code"] == "listing_changed"
    out = run(
        lambda _: httpx.Response(200, json={"offset": 0, "columns": [], "rowCount": 9, "rows": []}),
        "unilab",
        "rows",
        "--upload-id",
        "4",
        "--all",
        status=30,
    )
    assert out["error"]["code"] == "invalid_response"


def test_download_verifies_raw_bytes_and_refuses_overwrite(run, tmp_path):
    raw = b"\xef\xbb\xbfA,B\r\n001,2.0\r\n"
    sha = hashlib.sha256(raw).hexdigest()
    path = tmp_path / "copy.csv"
    headers = {
        "content-disposition": 'attachment; filename="../other.csv"',
        "x-content-sha256": "0" * 64,
    }

    def respond(request):
        assert request.url.path == BASE + "/12/download"
        return httpx.Response(200, content=raw, headers=headers)

    args = ["unilab", "download", "--upload-id", "12", "--output", str(path)]
    assert run(respond, *args, status=2)["error"]["code"] == "checksum_mismatch"
    assert not path.exists()
    headers["x-content-sha256"] = sha
    assert run(respond, *args)["artifacts"][0]["sha256"] == sha
    assert path.read_bytes() == raw
    if os.name == "posix":
        assert path.stat().st_mode & 0o077 == 0
    path.write_bytes(b"before")
    assert run(respond, *args, status=2)["error"]["code"] == "file_exists"
    assert path.read_bytes() == b"before"


def test_errors_distinguish_scope_and_missing_source(run):
    out = run(
        lambda _: httpx.Response(403, json={"detail": {"code": "insufficient_scope"}}),
        "unilab",
        "list",
        status=11,
    )
    assert "--unilab" in out["error"]["action"]
    out = run(
        lambda _: httpx.Response(
            410, json={"ok": False, "error": {"code": "file_gone", "message": "gone"}}
        ),
        "unilab",
        "rows",
        "--upload-id",
        "2",
        status=2,
    )
    assert out["error"]["code"] == "file_gone"
