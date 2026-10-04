from __future__ import annotations

import io
import json
from types import SimpleNamespace
import urllib.error
import urllib.request

import pytest

from hqa import paper_account_source


class _Response:
    def __init__(self, body: str, status: int = 200) -> None:
        self.status = status
        self._body = body.encode("utf-8")

    def read(self) -> bytes:
        return self._body

    def close(self) -> None:
        return None

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return None


def _ok_response(body: str) -> object:
    return _Response(body)


def _snapshot_body(equity: float = 100_000.0) -> str:
    return json.dumps(
        {
            "account_id": "default",
            "account_exists": True,
            "account": {
                "account_id": "default",
                "base_currency": "USD",
                "initial_cash": 100_000.0,
                "cash": equity,
                "reserved_cash": 0.0,
                "available_cash": equity,
                "equity": equity,
                "realized_pnl": 0.0,
                "unrealized_pnl": 0.0,
                "pnl_abs": 0.0,
                "pnl_pct": 0.0,
                "invested_pct": 0.0,
                "kill_switch": True,
                "price_source": {"kind": "futu_snapshot", "as_of": None},
                "positions": [],
                "pending_orders": [],
                "created_at": "2026-08-14T00:00:00+00:00",
                "updated_at": "2026-08-14T22:06:52+00:00",
                "storage_mode": "canonical",
                "stale": False,
                "warnings": [],
                "reconciliation": None,
            },
        }
    )


class _Recorder:
    def __init__(self, response) -> None:
        self._response = response
        self.calls: list[str] = []

    def __call__(self, request, timeout=None):
        self.calls.append(str(request))
        return self._response


def test_fetch_backend_snapshot_success_uses_loopback_url() -> None:
    recorder = _Recorder(_ok_response(_snapshot_body()))
    exit_code, output = paper_account_source.fetch_backend_snapshot(
        _urlopen=recorder, timeout=5
    )
    assert exit_code == 0
    assert json.loads(output)["account"]["storage_mode"] == "canonical"
    assert len(recorder.calls) == 1
    url = recorder.calls[0]
    assert url.startswith("http://127.0.0.1:8765/api/paper/account/snapshot")


def test_fetch_backend_snapshot_disables_environment_proxies(monkeypatch) -> None:
    recorder = _Recorder(_ok_response(_snapshot_body()))

    def build_opener(handler):
        assert isinstance(handler, urllib.request.ProxyHandler)
        assert handler.proxies == {}
        return SimpleNamespace(open=recorder)

    monkeypatch.setattr(urllib.request, "build_opener", build_opener)

    exit_code, _output = paper_account_source.fetch_backend_snapshot(timeout=5)

    assert exit_code == 0
    assert len(recorder.calls) == 1


def test_fetch_backend_snapshot_http_error_maps_to_error_document() -> None:
    def _raise(request, timeout=None):
        raise urllib.error.HTTPError(
            str(request), 503, "unavailable", {}, io.BytesIO(b"db down")
        )

    exit_code, output = paper_account_source.fetch_backend_snapshot(_urlopen=_raise)
    assert exit_code != 0
    payload = json.loads(output)
    assert payload["error"]["code"] == "paper_account_snapshot_http_503"


def test_fetch_backend_snapshot_refuses_non_loopback_fail_closed() -> None:
    recorder = _Recorder(_ok_response(_snapshot_body()))
    exit_code, output = paper_account_source.fetch_backend_snapshot(
        base_url="http://example.com", _urlopen=recorder
    )
    assert exit_code != 0
    assert json.loads(output)["error"]["code"] == "paper_snapshot_source_not_loopback"
    assert recorder.calls == []


def test_fetch_backend_snapshot_rejects_non_default_account() -> None:
    exit_code, output = paper_account_source.fetch_backend_snapshot(
        account_id="other"
    )
    assert exit_code != 0
    assert (
        json.loads(output)["error"]["code"] == "paper_snapshot_source_account_unsupported"
    )


def test_backend_snapshot_url_env_override() -> None:
    url = paper_account_source.backend_snapshot_url(
        env={"HQA_PAPER_SNAPSHOT_BASE_URL": "http://localhost:9999"}
    )
    assert url == "http://localhost:9999"


def test_backend_snapshot_url_rejects_https_and_userinfo() -> None:
    with pytest.raises(paper_account_source.PaperAccountSourceError):
        paper_account_source.backend_snapshot_url(
            env={"HQA_PAPER_SNAPSHOT_BASE_URL": "https://127.0.0.1:8765"}
        )
    with pytest.raises(paper_account_source.PaperAccountSourceError):
        paper_account_source.backend_snapshot_url(
            env={"HQA_PAPER_SNAPSHOT_BASE_URL": "http://user:pw@127.0.0.1:8765"}
        )


@pytest.mark.parametrize(
    "base_url",
    ["http://[::1", "http://127.0.0.1:not-a-port"],
)
def test_fetch_backend_snapshot_maps_malformed_loopback_url_to_error_document(
    base_url: str,
) -> None:
    recorder = _Recorder(_ok_response(_snapshot_body()))

    exit_code, output = paper_account_source.fetch_backend_snapshot(
        base_url=base_url,
        _urlopen=recorder,
    )

    assert exit_code == 1
    assert json.loads(output)["error"]["code"] == "paper_snapshot_source_misconfigured"
    assert recorder.calls == []


@pytest.mark.parametrize(
    "timeout", ["", "bad", 0, -1, float("nan"), float("inf"), True]
)
def test_fetch_backend_snapshot_maps_invalid_explicit_timeout_to_error_document(
    timeout: object,
) -> None:
    recorder = _Recorder(_ok_response(_snapshot_body()))

    exit_code, output = paper_account_source.fetch_backend_snapshot(
        timeout=timeout,  # type: ignore[arg-type]
        _urlopen=recorder,
    )

    assert exit_code == 1
    assert json.loads(output)["error"]["code"] == "paper_snapshot_source_misconfigured"
    assert recorder.calls == []
