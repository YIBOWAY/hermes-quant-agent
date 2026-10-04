from __future__ import annotations

import io
import json
import urllib.error

import pytest

from hqa import ops_digest_cli


REAL_DIGEST = "447141c1b769e8eeefc8f87148984f6b0e0f9fb94456a40f981e91362273af1c"


class _BookResponse(io.BytesIO):
    def __init__(self, payload: dict) -> None:
        super().__init__(json.dumps(payload).encode("utf-8"))

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return None


def _observation() -> dict:
    return {
        "kind": "hung_observation",
        "sleeve_id": "sleeve-old-canary",
        "source_digest": REAL_DIGEST,
        "candidate_code_digest": REAL_DIGEST,
    }


def _book(sleeve_official: bool) -> dict:
    return {
        "contract": "hqa.assistant_remote_book/v1",
        "candidates": [
            {
                "candidate_id": "artifact-x",
                "status": "hung" if sleeve_official else "hung",
                "sleeve_id": "sleeve-old-canary" if sleeve_official else "sleeve-other",
                "source_digest": REAL_DIGEST,
                "candidate_code_digest": REAL_DIGEST,
                "fossil": None if sleeve_official else True,
            }
        ],
        "fossils": [],
        "hung_count": 1 if sleeve_official else 0,
    }


def test_cli_arms_book_check_by_default(monkeypatch, capsys) -> None:
    monkeypatch.delenv("HQA_OPS_DIGEST_BOOK_URL", raising=False)
    seen = []

    def fake_urlopen(url, timeout=None):
        seen.append(str(url))
        return _BookResponse(_book(sleeve_official=False))

    monkeypatch.setattr(ops_digest_cli.urllib.request, "urlopen", fake_urlopen)
    monkeypatch.setattr(
        "sys.stdin", io.TextIOWrapper(io.BytesIO(json.dumps(_observation()).encode()))
    )

    code = ops_digest_cli.main(["ingest"])

    assert code == 2
    payload = json.loads(capsys.readouterr().out)
    assert payload == {"ok": False, "code": "observation_book_sleeve_unknown"}
    assert seen == [
        "http://127.0.0.1:8765/api/assistant/remote/book"
    ]


def test_cli_default_book_check_accepts_official_sleeve(monkeypatch, capsys) -> None:
    monkeypatch.delenv("HQA_OPS_DIGEST_BOOK_URL", raising=False)

    def fake_urlopen(url, timeout=None):
        return _BookResponse(_book(sleeve_official=True))

    monkeypatch.setattr(ops_digest_cli.urllib.request, "urlopen", fake_urlopen)
    monkeypatch.setattr(
        "sys.stdin", io.TextIOWrapper(io.BytesIO(json.dumps(_observation()).encode()))
    )

    code = ops_digest_cli.main(["ingest"])

    assert code == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["ok"] is True
    assert payload["book_verified"] is True


def test_cli_book_check_can_be_disabled_for_sealed_tests(monkeypatch, capsys) -> None:
    monkeypatch.setenv("HQA_OPS_DIGEST_BOOK_URL", "off")
    called = []

    def fake_urlopen(url, timeout=None):
        called.append(str(url))
        return _BookResponse(_book(sleeve_official=False))

    monkeypatch.setattr(ops_digest_cli.urllib.request, "urlopen", fake_urlopen)
    monkeypatch.setattr(
        "sys.stdin", io.TextIOWrapper(io.BytesIO(json.dumps(_observation()).encode()))
    )

    code = ops_digest_cli.main(["ingest"])

    assert code == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["ok"] is True
    assert "book_verified" not in payload
    assert called == []


def test_cli_yesterday_prints_absence_without_touching_the_book(
    monkeypatch, capsys
) -> None:
    called = []

    def fake_urlopen(url, timeout=None):
        called.append(str(url))
        raise AssertionError("yesterday must not fetch the book")

    monkeypatch.setattr(ops_digest_cli.urllib.request, "urlopen", fake_urlopen)
    monkeypatch.setattr(
        "sys.stdin",
        io.TextIOWrapper(
            io.BytesIO(
                json.dumps(
                    {
                        "yesterday": {
                            "date": "2026-08-18",
                            "status": "absent",
                            "label_zh": "昨日观察：缺席（未运行）",
                            "counts_as_observation_day": False,
                            "is_no_signal": False,
                        }
                    }
                ).encode()
            )
        ),
    )

    code = ops_digest_cli.main(["yesterday"])

    assert code == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["ok"] is True
    assert payload["label_zh"] == "昨日观察：缺席（未运行）"
    assert payload["counts_as_observation_day"] is False
    assert payload["is_no_signal"] is False
    assert called == []


def test_cli_rejects_non_loopback_book_url(monkeypatch, capsys) -> None:
    monkeypatch.setenv("HQA_OPS_DIGEST_BOOK_URL", "http://example.com/book")
    monkeypatch.setattr(
        "sys.stdin", io.TextIOWrapper(io.BytesIO(json.dumps(_observation()).encode()))
    )

    code = ops_digest_cli.main(["ingest"])

    assert code == 2
    payload = json.loads(capsys.readouterr().out)
    assert payload == {"ok": False, "code": "observation_book_unavailable"}


def test_cli_book_unreachable_fails_closed(monkeypatch, capsys) -> None:
    monkeypatch.delenv("HQA_OPS_DIGEST_BOOK_URL", raising=False)

    def fake_urlopen(url, timeout=None):
        raise urllib.error.URLError("backend down")

    monkeypatch.setattr(ops_digest_cli.urllib.request, "urlopen", fake_urlopen)
    monkeypatch.setattr(
        "sys.stdin", io.TextIOWrapper(io.BytesIO(json.dumps(_observation()).encode()))
    )

    code = ops_digest_cli.main(["ingest"])

    assert code == 2
    payload = json.loads(capsys.readouterr().out)
    assert payload == {"ok": False, "code": "observation_book_unavailable"}
