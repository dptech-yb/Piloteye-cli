from __future__ import annotations

import json
import sys
from importlib import metadata

import pytest

from datacore_cli import __version__
from datacore_cli.main import _parser, main, suite_main


@pytest.mark.parametrize("name", ["pd", "piloteye-data", "dc", "datacore", "pe", "piloteye"])
def test_all_entry_points(name, monkeypatch, capsys, tmp_path):
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("USERPROFILE", str(tmp_path))
    monkeypatch.setattr(sys, "argv", [name + ".exe"])
    suite = name in {"pe", "piloteye"}
    entry = suite_main if suite else main
    prefix = ["data"] if suite else []
    with pytest.raises(SystemExit) as version:
        entry([*prefix, "--version"])
    assert version.value.code == 0
    assert capsys.readouterr().out.strip() == " ".join([name, *prefix, __version__])
    assert entry([*prefix, "--json", "skills", "list"]) == 0
    result = json.loads(capsys.readouterr().out)
    assert result["command"] == "skills.list"
    assert "datacore-neware" in result["data"]["skills"]


def test_suite_dispatch_preserves_options_and_identity(monkeypatch, capsys):
    calls = []
    monkeypatch.setattr("datacore_cli.main.load_token", lambda url: calls.append(url) or "")
    for fn, prefix in [(main, []), (suite_main, ["data"])]:
        assert fn([*prefix, "--json", "--base-url", "https://example.test/", "whoami"]) == 10
        assert json.loads(capsys.readouterr().out)["error"]["code"] == "authentication_required"
    assert calls == ["https://example.test"] * 2
    with pytest.raises(SystemExit) as error:
        suite_main(["unknown", "data", "login"])
    assert error.value.code == 2
    assert len(calls) == 2


@pytest.mark.parametrize(
    ("short", "long"),
    [
        (["login", "--neware", "--no-browser"], ["auth", "login", "--neware", "--no-browser"]),
        (["login", "--install-token-stdin"], ["auth", "login", "--install-token-stdin"]),
        (["whoami"], ["auth", "status"]),
        (["logout"], ["auth", "logout"]),
    ],
)
def test_auth_shortcuts(short, long):
    parser = _parser()
    assert parser.parse_args(short) == parser.parse_args(long)


def test_login_mutually_exclusive_options():
    with pytest.raises(SystemExit) as error:
        _parser().parse_args(["login", "--neware", "--install-token-stdin"])
    assert error.value.code == 2


def test_legacy_distribution(monkeypatch):
    from datacore_cli.main import _distribution

    def version(name):
        if name == "datacore-cli":
            return __version__
        raise metadata.PackageNotFoundError(name)

    monkeypatch.setattr(metadata, "version", version)
    assert _distribution() == "datacore-cli"
