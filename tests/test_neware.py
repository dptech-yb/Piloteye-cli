from __future__ import annotations

import json

import httpx
import pytest

from datacore_cli.errors import DataCoreCliError
from datacore_cli.main import STANDARD_SCOPES, _parser, main
from datacore_cli.platform import PlatformEngine


def test_channel_machine_output_and_request(monkeypatch, capsys):
    calls = []
    barcode = "00-aB%_"
    original = httpx.Client

    def handle(request):
        calls.append(request)
        assert request.method == "POST"
        assert request.url.path == "/api/cli-platform/neware/channel"
        assert not request.url.query
        assert json.loads(request.content) == {"barcode": barcode}
        return httpx.Response(
            200,
            json={
                "summary": "多条记录",
                "warnings": ["仅同步记录"],
                "barcode": barcode,
                "source": "neware_replica",
                "realtime": False,
                "status": "ambiguous",
                "candidate": None,
                "records": [],
            },
        )

    monkeypatch.setattr("datacore_cli.main.load_token", lambda _: "synthetic")
    monkeypatch.setattr(
        "datacore_cli.transport.httpx.Client",
        lambda **kw: original(transport=httpx.MockTransport(handle), **kw),
    )
    command = ["neware", "channel", "--barcode", barcode]
    for argv in (["--json", *command], [*command, "--json"]):
        assert main(argv) == 0
        out = json.loads(capsys.readouterr().out)
        assert out["ok"] and out["command"] == "neware.channel"
        assert out["data"]["candidate"] is None and out["data"]["status"] == "ambiguous"
        assert out["warnings"] == ["仅同步记录"]
    assert len(calls) == 2


@pytest.mark.parametrize("value", ["", " ", "a\nb", 123, "X" * 129])
def test_reject_invalid_barcode_before_network(value):
    with pytest.raises(DataCoreCliError) as exc:
        PlatformEngine(None).execute("neware.channel", {"barcode": value})
    assert exc.value.code == "invalid_barcode"


def test_scope_opt_in_and_no_automatic_retry(monkeypatch, capsys):
    assert "neware:read" not in STANDARD_SCOPES
    assert not _parser().parse_args(["auth", "login"]).neware
    with pytest.raises(SystemExit):
        _parser().parse_args(["auth", "login", "--neware", "--install-token-stdin"])
    calls = []
    original = httpx.Client

    def handle(request):
        calls.append(request)
        assert json.loads(request.content)["scopes"] == [*STANDARD_SCOPES, "neware:read"]
        return httpx.Response(
            400,
            json={"detail": {"code": "invalid_scope", "message": "不支持的授权范围：neware:read"}},
        )

    monkeypatch.setattr(
        "datacore_cli.main.httpx.Client",
        lambda **kw: original(transport=httpx.MockTransport(handle), **kw),
    )
    assert main(["--json", "auth", "login", "--neware"]) != 0
    assert json.loads(capsys.readouterr().out)["error"]["code"] == "neware_unavailable"
    assert len(calls) == 1


def test_no_scope_does_not_fall_back_or_reauthenticate():
    class Denied:
        def post(self, *_args, **_kwargs):
            raise DataCoreCliError("denied", status_code=403, code="insufficient_scope")

    with pytest.raises(DataCoreCliError) as caught:
        PlatformEngine(Denied()).execute("neware.channel", {"barcode": "EXAMPLE"})
    assert "--neware" in caught.value.action


def test_reject_other_barcode():
    class Wrong:
        def post(self, *_args, **_kwargs):
            return {
                "source": "neware_replica",
                "realtime": False,
                "barcode": "OTHER",
                "summary": "",
                "warnings": [],
            }

    with pytest.raises(DataCoreCliError) as caught:
        PlatformEngine(Wrong()).execute("neware.channel", {"barcode": "EXAMPLE"})
    assert caught.value.code == "invalid_channel_response"


def test_missing_token_prompts_for_neware_login(monkeypatch, capsys):
    monkeypatch.setattr("datacore_cli.main.load_token", lambda _: "")
    assert main(["neware", "channel", "--barcode", "EXAMPLE-001", "--json"]) == 10
    assert "--neware" in json.loads(capsys.readouterr().out)["error"]["action"]


def page(cursor="second", more=False):
    return {
        "source": "neware_replica",
        "realtime": False,
        "status": "ok",
        "testId": "9007199254740993",
        "summary": "已读取",
        "points": [{"seqNo": 1 if more else 2, "recordedAt": "2026-01-01T02:00:00+08:00"}],
        "nextCursor": cursor,
        "hasMore": more,
        "warnings": ["同步延迟"],
    }


def test_records_pagination_and_incremental(monkeypatch, capsys):
    original = httpx.Client
    test_id = page()["testId"]
    calls = []

    def handle(request):
        assert request.method == "POST" and not request.url.query
        assert request.url.path == "/api/cli-platform/neware/records"
        data = json.loads(request.content)
        calls.append(data)
        cursor = data.get("cursor")
        if cursor == "second":
            body = dict(page(), status="empty", points=[])
        else:
            body = page() if cursor else page("first", True)
        return httpx.Response(200, json=body)

    monkeypatch.setattr("datacore_cli.main.load_token", lambda _: "synthetic")
    monkeypatch.setattr(
        "datacore_cli.transport.httpx.Client",
        lambda **kw: original(transport=httpx.MockTransport(handle), **kw),
    )
    args = ["neware", "records", "--test-id", test_id, "--limit", "1"]
    assert main([*args, "--all", "--json"]) == 0
    out = json.loads(capsys.readouterr().out)
    base = {"testId": test_id, "limit": 1}
    assert calls == [base, dict(base, cursor="first")]
    assert out["command"] == "neware.records" and out["warnings"] == ["同步延迟"]
    assert [p["seqNo"] for p in out["data"]["points"]] == [1, 2]
    assert out["data"]["count"] == 2 and not out["data"]["hasMore"]
    assert main(["--json", *args, "--cursor", out["data"]["nextCursor"]]) == 0
    tail = json.loads(capsys.readouterr().out)["data"]
    assert calls[-1] == dict(base, cursor="second")
    assert tail["nextCursor"] == "second" and tail["points"] == []


@pytest.mark.parametrize(
    "params",
    [
        {"test_id": "1/2"},
        {"test_id": "1", "limit": 0},
        {"test_id": "1", "limit": 2001},
        {"test_id": 1},
    ],
)
def test_bad_records_request(params):
    with pytest.raises(DataCoreCliError):
        PlatformEngine(None).execute("neware.records", params)


@pytest.mark.parametrize("override", [{"testId": "2"}, {"nextCursor": "same"}, {"realtime": True}])
def test_wrong_or_repeated_page_rejected(override):
    class Bad:
        def post(self, *args, **kwargs):
            return {**page(), **override}

    with pytest.raises(DataCoreCliError, match="测点"):
        PlatformEngine(Bad()).execute(
            "neware.records", {"test_id": page()["testId"], "cursor": "same"}
        )
