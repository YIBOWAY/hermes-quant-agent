from __future__ import annotations

import hashlib
import json
import subprocess
from typing import Any, Mapping

import pytest

from hqa.chat_research_workflow import (
    ChatResearchCoordinator,
    ChatResearchError,
    SubprocessPlatformResearchPort,
)

SELECTORS = {
    "command_id": "command-chat-research-1",
    "platform_session_id": "platform-session-1",
    "hermes_session_id": "hermes-session-1",
    "hermes_run_id": "hermes-run-1",
}
PROJECTION_CONTRACT = "hqa.assistant_remote_research/v1"
CANDIDATE_CODE = "factor_id = 'verified_factor'"
CANDIDATE_DIGEST = hashlib.sha256(CANDIDATE_CODE.encode("utf-8")).hexdigest()


def _projection_identity(request: Mapping[str, Any]) -> dict[str, Any]:
    return {
        "contract": PROJECTION_CONTRACT,
        "operation_id": request["operation_id"],
        "material_digest": request["material_digest"],
        "request_id": "request-d34-1",
        "job_id": "job-d34-1",
        "job_key": "job-key-d34-1",
        "evidence": None,
        **{key: request[key] for key in SELECTORS},
    }


def _evidence(
    request: Mapping[str, Any],
    *,
    verified: bool,
) -> dict[str, Any]:
    digest = "f" * 64
    href = f"/api/assistant/remote/evidence/{request['operation_id']}/{digest}"
    dsr = {"passed": True} if verified else None
    return {
        "manifest_digest": digest,
        "href": href,
        "candidate_code_digest": CANDIDATE_DIGEST if verified else None,
        "candidate_code": CANDIDATE_CODE if verified else None,
        "candidate_code_href": f"{href}#candidate-code",
        "qlib_receipt_digest": "b" * 64 if verified else None,
        "qlib_receipt_href": f"{href}#qlib-receipt",
        "platform_receipt_digest": "c" * 64 if verified else None,
        "platform_receipt_href": f"{href}#platform-receipt",
        "comparison_digest": "d" * 64 if verified else None,
        "comparison_href": f"{href}#comparison",
        "comparison": {"accepted": True} if verified else None,
        "cost_model": {"commission_bps": 1, "slippage_bps": 5} if verified else None,
        "failed_phase": None if verified else "research",
        "failure_code": None if verified else "research_failed",
        "dsr": dsr,
        "verification_gates": (
            {
                "dsr": dsr,
                "max_hung_correlation": None,
                "cost_sensitivity": {"passed": True},
            }
            if verified
            else None
        ),
        "performance": (
            {
                "total_return": 0.12,
                "sharpe_annual": 1.4,
                "max_drawdown": 0.08,
                "turnover_period": 0.2,
                "n_periods": 240,
                "window_start": "2025-01-02",
                "window_end": "2025-12-16",
            }
            if verified
            else None
        ),
    }


def _result_reply(
    *,
    status: str,
    operation_id: str,
    material_digest: str,
    code: str,
    message: str,
) -> dict[str, Any]:
    provenance = {
        "operation_id": operation_id,
        "material_digest": material_digest,
        "job_id": "job-d34-1",
        "job_key": "job-key-d34-1",
    }
    if status == "candidate_ready":
        provenance.update(
            {"candidate_id": "candidate-d34-1", "source_digest": CANDIDATE_DIGEST}
        )
    if status in {"candidate_ready", "failed", "outcome_unknown"}:
        bound_evidence = _evidence(
            {"operation_id": operation_id},
            verified=status == "candidate_ready",
        )
        provenance.update(
            {
                "evidence_manifest_digest": bound_evidence["manifest_digest"],
                "evidence_href": bound_evidence["href"],
            }
        )
    reply = {
        "status": status,
        "code": code,
        "message": message,
        "provenance": provenance,
    }
    if status == "candidate_ready":
        reply.update(
            {
                "display_name_zh": "已验证因子",
                "summary_zh": "已完成双引擎研究验证。",
            }
        )
    return reply


class _PlatformPort:
    def __init__(self) -> None:
        self.calls: list[dict[str, Any]] = []

    def enqueue(self, request: Mapping[str, Any]) -> Mapping[str, Any]:
        self.calls.append(dict(request))
        raise AssertionError("incomplete material must not call Platform")


class _SuccessPlatformPort:
    def __init__(self) -> None:
        self.calls: list[dict[str, Any]] = []

    def enqueue(self, request: Mapping[str, Any]) -> Mapping[str, Any]:
        call = dict(request)
        self.calls.append(call)
        return {
            **_projection_identity(call),
            "status": "candidate_ready",
            "terminal": True,
            "outcome": "verified_candidate",
            "evidence": _evidence(call, verified=True),
            "candidate_id": "candidate-d34-1",
            "source_digest": CANDIDATE_DIGEST,
            "result_reply": _result_reply(
                status="candidate_ready",
                operation_id=call["operation_id"],
                material_digest=call["material_digest"],
                code="verified_candidate_ready",
                message="候选已验证，可在策略库查看。",
            ),
        }


class _TerminalPlatformPort:
    def __init__(self, outcome: str) -> None:
        self.outcome = outcome
        self.calls: list[dict[str, Any]] = []

    def enqueue(self, request: Mapping[str, Any]) -> Mapping[str, Any]:
        call = dict(request)
        self.calls.append(call)
        status = "failed" if self.outcome == "failed" else "outcome_unknown"
        return {
            **_projection_identity(call),
            "status": status,
            "terminal": True,
            "outcome": self.outcome,
            "evidence": _evidence(call, verified=False),
            "result_reply": _result_reply(
                status=status,
                operation_id=call["operation_id"],
                material_digest=call["material_digest"],
                code=(
                    "research_failed"
                    if self.outcome == "failed"
                    else "research_outcome_unknown"
                ),
                message=(
                    "研究作业失败，没有生成已验证候选。"
                    if self.outcome == "failed"
                    else "研究结果仍不可确认，请按同一 operation 查询。"
                ),
            ),
        }


class _ProjectionPlatformPort:
    def __init__(self, changes: Mapping[str, Any]) -> None:
        self.changes = dict(changes)
        self.calls: list[dict[str, Any]] = []

    def enqueue(self, request: Mapping[str, Any]) -> Mapping[str, Any]:
        call = dict(request)
        self.calls.append(call)
        projection = {
            **_projection_identity(call),
            "status": "candidate_ready",
            "terminal": True,
            "outcome": "verified_candidate",
            "evidence": _evidence(call, verified=True),
            "candidate_id": "candidate-d34-1",
            "source_digest": CANDIDATE_DIGEST,
            "result_reply": _result_reply(
                status="candidate_ready",
                operation_id=call["operation_id"],
                material_digest=call["material_digest"],
                code="verified_candidate_ready",
                message="候选已验证，可在策略库查看。",
            ),
        }
        projection.update(self.changes)
        return projection


def test_incomplete_material_asks_one_deterministic_question_without_platform_call():
    platform = _PlatformPort()
    coordinator = ChatResearchCoordinator(platform=platform, selectors=SELECTORS)

    first = coordinator.coordinate(dict(SELECTORS))
    second = coordinator.coordinate({**SELECTORS, "note": "研究市场反转"})

    assert first == {
        "contract": "hqa.chat_research/v1",
        "ok": True,
        "status": "needs_input",
        "missing_fields": ["note", "formula", "universe"],
        "question": "请补充研究说明（note）、可执行公式（formula）、有顺序的标的列表（universe）。",
    }
    assert second == {
        "contract": "hqa.chat_research/v1",
        "ok": True,
        "status": "needs_input",
        "missing_fields": ["formula", "universe"],
        "question": "请补充可执行公式（formula）、有顺序的标的列表（universe）。",
    }
    assert platform.calls == []


def test_complete_material_is_digest_bound_and_returns_verified_candidate():
    platform = _SuccessPlatformPort()
    coordinator = ChatResearchCoordinator(platform=platform, selectors=SELECTORS)
    request = {
        **SELECTORS,
        "note": "研究短周期反转",
        "formula": "score = -return_5d",
        "universe": ["NVDA", "AAPL"],
    }

    result = coordinator.coordinate(request)

    material = {
        "formula": request["formula"],
        "note": request["note"],
        "universe": request["universe"],
    }
    material_digest = hashlib.sha256(
        json.dumps(
            material,
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
        ).encode("utf-8")
    ).hexdigest()
    operation_id = hashlib.sha256(
        json.dumps(
            {
                "contract": "hqa.chat_research_operation/v1",
                "hermes_session_id": SELECTORS["hermes_session_id"],
                "material_digest": material_digest,
                "platform_session_id": SELECTORS["platform_session_id"],
            },
            ensure_ascii=True,
            sort_keys=True,
            separators=(",", ":"),
        ).encode("utf-8")
    ).hexdigest()
    assert platform.calls == [
        {
            **request,
            "material_digest": material_digest,
            "operation_id": operation_id,
        }
    ]
    assert result == {
        "contract": "hqa.chat_research/v1",
        "ok": True,
        "status": "verified_candidate",
        "operation_id": operation_id,
        "material_digest": material_digest,
        "candidate_id": "candidate-d34-1",
        "source_digest": CANDIDATE_DIGEST,
        "result_reply": _result_reply(
            status="candidate_ready",
            operation_id=operation_id,
            material_digest=material_digest,
            code="verified_candidate_ready",
            message="候选已验证，可在策略库查看。",
        ),
    }
    assert result["result_reply"]["display_name_zh"] == "已验证因子"


def test_material_digest_and_platform_request_use_trimmed_canonical_values():
    platform = _SuccessPlatformPort()
    coordinator = ChatResearchCoordinator(platform=platform, selectors=SELECTORS)

    coordinator.coordinate(
        {
            **SELECTORS,
            "note": "  研究短周期反转  ",
            "formula": "\nscore = -return_5d\t",
            "universe": [" nvda ", "aApL"],
        }
    )

    call = platform.calls[0]
    assert call["note"] == "研究短周期反转"
    assert call["formula"] == "score = -return_5d"
    assert call["universe"] == ["NVDA", "AAPL"]
    expected_digest = hashlib.sha256(
        json.dumps(
            {
                "note": call["note"],
                "formula": call["formula"],
                "universe": call["universe"],
            },
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
        ).encode("utf-8")
    ).hexdigest()
    assert call["material_digest"] == expected_digest


def test_mixed_case_duplicate_universe_is_rejected_before_platform() -> None:
    platform = _PlatformPort()
    coordinator = ChatResearchCoordinator(platform=platform, selectors=SELECTORS)

    with pytest.raises(ChatResearchError) as rejected:
        coordinator.coordinate(
            {
                **SELECTORS,
                "note": "研究短周期反转",
                "formula": "score = -return_5d",
                "universe": ["SPY", " spy "],
            }
        )

    assert rejected.value.code == "chat_research_invalid_request"
    assert platform.calls == []


@pytest.mark.parametrize("selector", tuple(SELECTORS))
def test_runtime_selector_substitution_is_rejected_before_platform(selector: str):
    platform = _PlatformPort()
    coordinator = ChatResearchCoordinator(platform=platform, selectors=SELECTORS)
    request = {
        **SELECTORS,
        selector: SELECTORS[selector] + "-substituted",
        "note": "研究短周期反转",
        "formula": "score = -return_5d",
        "universe": ["NVDA", "AAPL"],
    }

    with pytest.raises(ChatResearchError, match="runtime selector mismatch") as exc:
        coordinator.coordinate(request)

    assert exc.value.code == "chat_research_selector_mismatch"
    assert platform.calls == []


def test_closed_request_rejects_extra_fields_before_platform():
    platform = _PlatformPort()
    coordinator = ChatResearchCoordinator(platform=platform, selectors=SELECTORS)

    with pytest.raises(ChatResearchError, match="request fields are invalid") as exc:
        coordinator.coordinate({**SELECTORS, "hang_if_pass": True})

    assert exc.value.code == "chat_research_invalid_request"
    assert platform.calls == []


@pytest.mark.parametrize(
    ("outcome", "status", "reply"),
    (
        ("failed", "failed", "研究作业失败，没有生成已验证候选。"),
        (
            "outcome_unknown",
            "outcome_unknown",
            "研究结果仍不可确认，请按同一 operation 查询。",
        ),
    ),
)
def test_failure_or_unknown_never_claims_a_candidate(
    outcome: str,
    status: str,
    reply: str,
):
    platform = _TerminalPlatformPort(outcome)
    coordinator = ChatResearchCoordinator(platform=platform, selectors=SELECTORS)

    result = coordinator.coordinate(
        {
            **SELECTORS,
            "note": "研究短周期反转",
            "formula": "score = -return_5d",
            "universe": ["NVDA", "AAPL"],
        }
    )

    assert result["ok"] is False
    assert result["status"] == status
    assert result["result_reply"]["message"] == reply
    assert "candidate_id" not in result
    assert "source_digest" not in result
    assert len(platform.calls) == 1


@pytest.mark.parametrize(
    "changes",
    (
        {"operation_id": "b" * 64},
        {"material_digest": "c" * 64},
        {"terminal": False},
        {"outcome": "queued"},
        {"status": "failed"},
        {"source_digest": "not-a-digest"},
        {"candidate_id": ""},
    ),
)
def test_projection_must_match_the_exact_terminal_operation(changes: dict[str, Any]):
    platform = _ProjectionPlatformPort(changes)
    coordinator = ChatResearchCoordinator(platform=platform, selectors=SELECTORS)

    with pytest.raises(ChatResearchError, match="terminal projection mismatch") as exc:
        coordinator.coordinate(
            {
                **SELECTORS,
                "note": "研究短周期反转",
                "formula": "score = -return_5d",
                "universe": ["NVDA", "AAPL"],
            }
        )

    assert exc.value.code == "chat_research_projection_mismatch"
    assert len(platform.calls) == 1


def test_verified_projection_requires_passed_dsr_and_cost_gates() -> None:
    class FailedGatePort(_SuccessPlatformPort):
        def enqueue(self, request):
            projection = json.loads(json.dumps(super().enqueue(request)))
            projection["evidence"]["dsr"]["passed"] = False
            projection["evidence"]["verification_gates"]["dsr"]["passed"] = False
            return projection

    coordinator = ChatResearchCoordinator(platform=FailedGatePort(), selectors=SELECTORS)

    with pytest.raises(ChatResearchError) as rejected:
        coordinator.coordinate(
            {
                **SELECTORS,
                "note": "研究短周期反转",
                "formula": "score = -return_5d",
                "universe": ["NVDA", "AAPL"],
            }
        )

    assert rejected.value.code == "chat_research_projection_mismatch"


def test_verified_projection_rejects_nonfinite_correlation_gate() -> None:
    class InvalidCorrelationPort(_SuccessPlatformPort):
        def enqueue(self, request):
            projection = super().enqueue(request)
            projection["evidence"]["verification_gates"][
                "max_hung_correlation"
            ] = float("-inf")
            return projection

    coordinator = ChatResearchCoordinator(
        platform=InvalidCorrelationPort(),
        selectors=SELECTORS,
    )

    with pytest.raises(ChatResearchError) as rejected:
        coordinator.coordinate(
            {
                **SELECTORS,
                "note": "研究短周期反转",
                "formula": "score = -return_5d",
                "universe": ["NVDA", "AAPL"],
            }
        )

    assert rejected.value.code == "chat_research_projection_mismatch"


def test_verified_projection_rejects_candidate_code_digest_mismatch() -> None:
    class SubstitutedCodePort(_SuccessPlatformPort):
        def enqueue(self, request):
            projection = super().enqueue(request)
            projection["evidence"]["candidate_code"] = "substituted = True"
            return projection

    coordinator = ChatResearchCoordinator(
        platform=SubstitutedCodePort(),
        selectors=SELECTORS,
    )

    with pytest.raises(ChatResearchError) as rejected:
        coordinator.coordinate(
            {
                **SELECTORS,
                "note": "研究短周期反转",
                "formula": "score = -return_5d",
                "universe": ["NVDA", "AAPL"],
            }
        )

    assert rejected.value.code == "chat_research_projection_mismatch"


@pytest.mark.parametrize(
    "changes",
    (
        {"contract": "wrong-contract"},
        {"job_id": "job-substituted"},
        {"command_id": "command-substituted"},
        {"unexpected_projection_field": True},
    ),
)
def test_projection_contract_identity_and_fields_are_closed(changes: dict[str, Any]):
    platform = _ProjectionPlatformPort(changes)
    coordinator = ChatResearchCoordinator(platform=platform, selectors=SELECTORS)

    with pytest.raises(ChatResearchError, match="terminal projection mismatch"):
        coordinator.coordinate(
            {
                **SELECTORS,
                "note": "研究短周期反转",
                "formula": "score = -return_5d",
                "universe": ["NVDA", "AAPL"],
            }
        )


@pytest.mark.parametrize("code", ["verified_candidate_ready", "paper_running", "paper_activation_failed:hang_insufficient_funds"])
def test_failed_projection_cannot_use_verified_reply_code(code):
    class _SpoofedFailurePort(_TerminalPlatformPort):
        def enqueue(self, request: Mapping[str, Any]) -> Mapping[str, Any]:
            projection = dict(super().enqueue(request))
            reply = dict(projection["result_reply"])
            reply["code"] = code
            projection["result_reply"] = reply
            return projection

    coordinator = ChatResearchCoordinator(
        platform=_SpoofedFailurePort("failed"), selectors=SELECTORS
    )

    with pytest.raises(ChatResearchError, match="terminal projection mismatch"):
        coordinator.coordinate(
            {
                **SELECTORS,
                "note": "研究短周期反转",
                "formula": "score = -return_5d",
                "universe": ["NVDA", "AAPL"],
            }
        )


@pytest.mark.parametrize("code", ["paper_running", "paper_activation_failed:hang_insufficient_funds"])
def test_verified_candidate_accepts_automatic_activation_result(code):
    class AutoActivationPort(_SuccessPlatformPort):
        def enqueue(self, request):
            projection = dict(super().enqueue(request))
            projection["result_reply"]["code"] = code
            return projection

    coordinator = ChatResearchCoordinator(platform=AutoActivationPort(), selectors=SELECTORS)
    result = coordinator.coordinate({
        **SELECTORS, "note": "研究给定因子", "formula": "$close/Ref($close,5)-1",
        "universe": ["SPY", "QQQ"],
    })
    assert result["status"] == "verified_candidate"


@pytest.mark.parametrize(
    "reply",
    (
        "候选已验证",
        {"status": "candidate_ready", "code": "", "message": "ok", "provenance": {}},
        {
            "status": "failed",
            "code": "verified_candidate_ready",
            "message": "ok",
            "provenance": {
                "operation_id": "wrong",
                "material_digest": "wrong",
                "job_id": "job-1",
                "job_key": "key-1",
            },
        },
    ),
)
def test_result_reply_is_structured_and_exactly_bound(reply: object):
    platform = _ProjectionPlatformPort({"result_reply": reply})
    coordinator = ChatResearchCoordinator(platform=platform, selectors=SELECTORS)

    with pytest.raises(ChatResearchError, match="terminal projection mismatch"):
        coordinator.coordinate(
            {
                **SELECTORS,
                "note": "研究短周期反转",
                "formula": "score = -return_5d",
                "universe": ["NVDA", "AAPL"],
            }
        )


def test_verified_reply_candidate_lineage_must_match_projection():
    class _BadLineagePort(_SuccessPlatformPort):
        def enqueue(self, request: Mapping[str, Any]) -> Mapping[str, Any]:
            projection = dict(super().enqueue(request))
            reply = dict(projection["result_reply"])
            provenance = dict(reply["provenance"])
            provenance["candidate_id"] = "candidate-substituted"
            reply["provenance"] = provenance
            projection["result_reply"] = reply
            return projection

    coordinator = ChatResearchCoordinator(
        platform=_BadLineagePort(), selectors=SELECTORS
    )

    with pytest.raises(ChatResearchError, match="terminal projection mismatch"):
        coordinator.coordinate(
            {
                **SELECTORS,
                "note": "研究短周期反转",
                "formula": "score = -return_5d",
                "universe": ["NVDA", "AAPL"],
            }
        )


@pytest.mark.parametrize(
    "changes",
    (
        {"note": 1},
        {"formula": False},
        {"note": "\ud800"},
        {"universe": "NVDA,AAPL"},
        {"universe": ["NVDA", ""]},
        {"universe": ["NVDA", 7]},
        {"missing_fields": [[]]},
    ),
)
def test_malformed_material_is_rejected_without_platform(changes: dict[str, Any]):
    platform = _PlatformPort()
    coordinator = ChatResearchCoordinator(platform=platform, selectors=SELECTORS)

    with pytest.raises(ChatResearchError, match="research material is invalid") as exc:
        coordinator.coordinate(
            {
                **SELECTORS,
                "note": "研究短周期反转",
                "formula": "score = -return_5d",
                "universe": ["NVDA", "AAPL"],
                **changes,
            }
        )

    assert exc.value.code == "chat_research_invalid_request"
    assert platform.calls == []


class _CommandRunner:
    def __init__(self, responses: list[dict[str, Any]]) -> None:
        self.responses = list(responses)
        self.calls: list[dict[str, Any]] = []

    def __call__(
        self, argv: list[str], **kwargs: Any
    ) -> subprocess.CompletedProcess[str]:
        self.calls.append({"argv": list(argv), **kwargs})
        return subprocess.CompletedProcess(
            argv,
            0,
            stdout=json.dumps(self.responses.pop(0), separators=(",", ":")),
            stderr="",
        )


class _RawCommandRunner:
    def __init__(self, stdout: str) -> None:
        self.stdout = stdout

    def __call__(
        self, argv: list[str], **_kwargs: Any
    ) -> subprocess.CompletedProcess[str]:
        return subprocess.CompletedProcess(argv, 0, stdout=self.stdout, stderr="")


def test_subprocess_port_explains_unsupported_formula_without_masking_it():
    def runner(argv, **_kwargs):
        return subprocess.CompletedProcess(
            argv, 2, stdout='{"ok":false,"code":"research_formula_unsupported"}', stderr=""
        )

    port = SubprocessPlatformResearchPort(
        command_prefix=["/platform/python", "-m", "quant_system.assistant_remote_cli"],
        command_runner=runner,
    )
    with pytest.raises(ChatResearchError) as exc:
        port.enqueue({**SELECTORS, "formula": "unsupported", "universe": ["SPY"]})
    assert exc.value.code == "research_formula_unsupported"
    assert "未创建研究任务" in exc.value.message


@pytest.mark.parametrize("mutation", ("duplicate", "nonfinite"))
def test_subprocess_port_rejects_non_strict_projection_json(mutation: str):
    request = {
        **SELECTORS,
        "note": "研究短周期反转",
        "formula": "score = -return_5d",
        "universe": ["NVDA", "AAPL"],
        "material_digest": "e" * 64,
        "operation_id": "d" * 64,
    }
    projection = {
        **_projection_identity(request),
        "status": "candidate_ready",
        "terminal": True,
        "outcome": "verified_candidate",
        "evidence": _evidence(request, verified=True),
        "candidate_id": "candidate-d34-1",
        "source_digest": CANDIDATE_DIGEST,
        "result_reply": _result_reply(
            status="candidate_ready",
            operation_id=request["operation_id"],
            material_digest=request["material_digest"],
            code="verified_candidate_ready",
            message="候选已验证，可在策略库查看。",
        ),
    }
    raw = json.dumps(projection, ensure_ascii=False, separators=(",", ":"))
    if mutation == "duplicate":
        raw = raw.replace(
            f'"contract":"{PROJECTION_CONTRACT}"',
            (f'"contract":"{PROJECTION_CONTRACT}","contract":"{PROJECTION_CONTRACT}"'),
            1,
        )
    else:
        raw = raw.replace(
            '"job_key":"job-key-d34-1"',
            '"job_key":"job-key-d34-1","metric":NaN',
            1,
        )
    port = SubprocessPlatformResearchPort(
        command_prefix=["/platform/python", "-m", "quant_system.assistant_remote_cli"],
        command_runner=_RawCommandRunner(raw),
    )

    with pytest.raises(ChatResearchError) as exc:
        port.enqueue(request)

    assert exc.value.code == "chat_research_platform_unavailable"


def test_subprocess_port_dispatches_once_and_returns_queued_immediately():
    operation_id = "d" * 64
    material_digest = "e" * 64
    request = {
        **SELECTORS,
        "note": "研究短周期反转",
        "formula": "score = -return_5d",
        "universe": ["NVDA", "AAPL"],
        "material_digest": material_digest,
        "operation_id": operation_id,
    }
    queued = {
        **_projection_identity(request),
        "status": "queued",
        "terminal": False,
        "outcome": "queued",
        "result_reply": _result_reply(
            status="queued",
            operation_id=operation_id,
            material_digest=material_digest,
            code="research_queued",
            message="研究作业已排队。",
        ),
    }
    runner = _CommandRunner([queued])
    port = SubprocessPlatformResearchPort(
        command_prefix=["/platform/python", "-m", "quant_system.assistant_remote_cli"],
        command_runner=runner,
    )
    result = port.enqueue(request)

    assert result == queued
    assert runner.calls[0]["argv"] == [
        "/platform/python",
        "-m",
        "quant_system.assistant_remote_cli",
        "research",
    ]
    assert len(runner.calls) == 1
    assert json.loads(runner.calls[0]["input"]) == request
    assert runner.calls[0]["input"] == json.dumps(
        request,
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    )
    dispatch_argv = " ".join(runner.calls[0]["argv"])
    for secret in (
        "研究短周期反转",
        "score = -return_5d",
        "NVDA",
        *SELECTORS.values(),
    ):
        assert secret not in dispatch_argv


class _IdempotentPlatformPort:
    def __init__(self) -> None:
        self.calls: list[dict[str, Any]] = []
        self.operations: dict[str, dict[str, Any]] = {}
        self.logical_enqueues = 0

    def enqueue(self, request: Mapping[str, Any]) -> Mapping[str, Any]:
        call = dict(request)
        self.calls.append(call)
        operation_id = call["operation_id"]
        if operation_id not in self.operations:
            self.logical_enqueues += 1
            self.operations[operation_id] = {
                key: value
                for key, value in call.items()
                if key not in {"command_id", "hermes_run_id"}
            }
        stable = {
            key: value
            for key, value in call.items()
            if key not in {"command_id", "hermes_run_id"}
        }
        if self.operations[operation_id] != stable:
            raise AssertionError("same operation changed stable request bytes")
        return {
            **_projection_identity(call),
            "status": "candidate_ready",
            "terminal": True,
            "outcome": "verified_candidate",
            "evidence": _evidence(call, verified=True),
            "candidate_id": "candidate-d34-1",
            "source_digest": CANDIDATE_DIGEST,
            "result_reply": _result_reply(
                status="candidate_ready",
                operation_id=operation_id,
                material_digest=call["material_digest"],
                code="verified_candidate_ready",
                message="候选已验证，可在策略库查看。",
            ),
        }


def test_same_operation_replay_has_one_logical_enqueue_and_identical_result():
    platform = _IdempotentPlatformPort()
    coordinator = ChatResearchCoordinator(platform=platform, selectors=SELECTORS)
    request = {
        **SELECTORS,
        "note": "研究短周期反转",
        "formula": "score = -return_5d",
        "universe": ["NVDA", "AAPL"],
    }

    first = coordinator.coordinate(request)
    second = coordinator.coordinate(request)

    assert first == second
    assert len(platform.calls) == 2
    assert platform.calls[0] == platform.calls[1]
    assert platform.logical_enqueues == 1


def test_same_session_material_across_commands_reuses_one_operation() -> None:
    platform = _IdempotentPlatformPort()
    first_selectors = dict(SELECTORS)
    second_selectors = {
        **SELECTORS,
        "command_id": "command-chat-research-2",
        "hermes_run_id": "hermes-run-2",
    }
    material = {
        "note": "研究短周期反转",
        "formula": "score = -return_5d",
        "universe": ["NVDA", "AAPL"],
    }

    first = ChatResearchCoordinator(
        platform=platform,
        selectors=first_selectors,
    ).coordinate({**first_selectors, **material})
    second = ChatResearchCoordinator(
        platform=platform,
        selectors=second_selectors,
    ).coordinate({**second_selectors, **material})

    assert first["operation_id"] == second["operation_id"]
    assert platform.logical_enqueues == 1
    assert len(platform.calls) == 2
