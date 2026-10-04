from __future__ import annotations

import io
import json
from typing import Any, Mapping

from hqa.chat_research_cli import main

SELECTORS = {
    "command_id": "command-chat-research-1",
    "platform_session_id": "platform-session-1",
    "hermes_session_id": "hermes-session-1",
    "hermes_run_id": "hermes-run-1",
}


def _material(
    *,
    status: str,
    note: str = "",
    formula: str = "",
    universe: list[str] | None = None,
    missing_fields: list[str] | None = None,
) -> dict[str, object]:
    return {
        "contract": "hqa.chat_research_material/v1",
        "status": status,
        "note": note,
        "formula": formula,
        "universe": universe or [],
        "missing_fields": missing_fields or [],
    }


class _NoCallPort:
    def __init__(self) -> None:
        self.calls: list[dict[str, Any]] = []

    def enqueue(self, request: Mapping[str, Any]) -> Mapping[str, Any]:
        self.calls.append(dict(request))
        raise AssertionError("incomplete input must not call Platform")


class _QueuedPort:
    def __init__(self) -> None:
        self.calls: list[dict[str, Any]] = []

    def enqueue(self, request: Mapping[str, Any]) -> Mapping[str, Any]:
        call = dict(request)
        self.calls.append(call)
        provenance = {
            "operation_id": call["operation_id"],
            "material_digest": call["material_digest"],
            "job_id": "job-chat-queued",
            "job_key": f"assistant-remote:{call['operation_id']}",
        }
        return {
            "contract": "hqa.assistant_remote_research/v1",
            "operation_id": call["operation_id"],
            "material_digest": call["material_digest"],
            "request_id": f"request-{str(call['operation_id'])[:12]}",
            "job_id": "job-chat-queued",
            "job_key": provenance["job_key"],
            **{key: call[key] for key in SELECTORS},
            "status": "queued",
            "terminal": False,
            "outcome": "queued",
            "result_reply": {
                "status": "queued",
                "code": "research_queued",
                "message": "Research request queued.",
                "provenance": provenance,
            },
            "evidence": None,
        }


def _run(
    body: str,
    *,
    platform: Any,
    monkeypatch,
    selectors: Mapping[str, str] = SELECTORS,
    argv: list[str] | None = None,
) -> tuple[int, dict[str, Any]]:
    monkeypatch.setattr("sys.stdin", io.StringIO(body))
    stdout = io.StringIO()
    monkeypatch.setattr("sys.stdout", stdout)
    code = main(argv or [], platform=platform, selectors=selectors)
    return code, json.loads(stdout.getvalue())


def test_cli_incomplete_request_returns_question_without_platform(monkeypatch):
    platform = _NoCallPort()

    code, document = _run(
        json.dumps(
            _material(
                status="needs_input",
                note="",
                formula="score=-return_5d",
                universe=["SPY"],
                missing_fields=["note"],
            )
        ),
        platform=platform,
        monkeypatch=monkeypatch,
    )

    assert code == 0
    assert document == {
        "contract": "hqa.chat_research/v1",
        "ok": True,
        "missing_fields": ["note"],
        "question": "请补充研究说明（note）。",
        "status": "needs_input",
    }
    assert platform.calls == []


def test_cli_rejects_declared_missing_fields_that_do_not_match_material(monkeypatch):
    platform = _NoCallPort()

    code, document = _run(
        json.dumps(
            _material(
                status="needs_input",
                note="",
                formula="score=-return_5d",
                universe=["SPY"],
                missing_fields=["formula"],
            )
        ),
        platform=platform,
        monkeypatch=monkeypatch,
    )

    assert code == 2
    assert document["error"]["code"] == "chat_research_invalid_request"
    assert platform.calls == []


def test_cli_rejects_non_string_missing_field_without_crashing(monkeypatch):
    platform = _NoCallPort()

    code, document = _run(
        json.dumps(
            {
                **_material(status="needs_input"),
                "missing_fields": [[]],
            }
        ),
        platform=platform,
        monkeypatch=monkeypatch,
    )

    assert code == 2
    assert document["error"]["code"] == "chat_research_invalid_request"
    assert platform.calls == []


def test_cli_accepts_missing_fields_as_a_set_and_emits_canonical_order(monkeypatch):
    platform = _NoCallPort()

    code, document = _run(
        json.dumps(
            _material(
                status="needs_input",
                note="",
                formula="",
                universe=["SPY"],
                missing_fields=["formula", "note"],
            )
        ),
        platform=platform,
        monkeypatch=monkeypatch,
    )

    assert code == 0
    assert document["missing_fields"] == ["note", "formula"]
    assert document["question"] == "请补充研究说明（note）、可执行公式（formula）。"
    assert platform.calls == []


def test_cli_complete_managed_material_enqueues_and_returns_immediately(monkeypatch):
    platform = _QueuedPort()

    code, document = _run(
        json.dumps(
            _material(
                status="material_ready",
                note="研究二十日反转",
                formula="Ref($close, 20) / $close - 1",
                universe=["SPY", "QQQ"],
            )
        ),
        platform=platform,
        monkeypatch=monkeypatch,
    )

    assert code == 0
    assert document["ok"] is True
    assert document["status"] == "queued"
    assert len(platform.calls) == 1
    assert platform.calls[0]["command_id"] == SELECTORS["command_id"]


def test_cli_rejects_duplicate_json_and_selector_injection(monkeypatch):
    platform = _NoCallPort()
    duplicate = (
        '{"contract":"hqa.chat_research_material/v1",'
        '"contract":"substituted","status":"needs_input",'
        '"note":"","formula":"","universe":[],"missing_fields":["note"]}'
    )

    duplicate_code, duplicate_result = _run(
        duplicate,
        platform=platform,
        monkeypatch=monkeypatch,
    )
    substituted_code, substituted_result = _run(
        json.dumps(
            {
                **_material(
                    status="needs_input",
                    missing_fields=["formula"],
                ),
                "hermes_run_id": "substituted",
            }
        ),
        platform=platform,
        monkeypatch=monkeypatch,
    )

    assert duplicate_code == substituted_code == 2
    assert duplicate_result["error"]["code"] == "chat_research_invalid_request"
    assert substituted_result["error"]["code"] == "chat_research_invalid_request"
    assert platform.calls == []
