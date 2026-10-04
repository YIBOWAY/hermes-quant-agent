"""Closed, digest-bound coordinator for one conversational research request."""

from __future__ import annotations

import hashlib
import json
import math
import re
import subprocess
from collections.abc import Callable, Sequence
from pathlib import Path
from typing import Any, Mapping, Protocol

_CONTRACT = "hqa.chat_research/v1"
_SELECTOR_FIELDS = (
    "command_id",
    "platform_session_id",
    "hermes_session_id",
    "hermes_run_id",
)
_REQUEST_FIELDS = frozenset(
    (*_SELECTOR_FIELDS, "note", "formula", "universe", "missing_fields")
)
_DIGEST_RE = re.compile(r"[0-9a-f]{64}\Z")
_OUTCOMES = frozenset({"verified_candidate", "failed", "outcome_unknown"})
_PROJECTION_CONTRACT = "hqa.assistant_remote_research/v1"
_OPERATION_ID_CONTRACT = "hqa.chat_research_operation/v1"
_PROJECTION_BASE_FIELDS = frozenset(
    {
        "contract",
        "operation_id",
        "material_digest",
        "request_id",
        "job_id",
        "job_key",
        *_SELECTOR_FIELDS,
        "status",
        "terminal",
        "outcome",
        "result_reply",
        "evidence",
    }
)
_PROJECTION_CANDIDATE_FIELDS = frozenset({"candidate_id", "source_digest"})


class _ProjectionJsonError(ValueError):
    pass


def _unique_json_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    document: dict[str, Any] = {}
    for key, value in pairs:
        if key in document:
            raise _ProjectionJsonError("duplicate JSON field")
        document[key] = value
    return document


def _reject_json_constant(_value: str) -> None:
    raise _ProjectionJsonError("non-finite JSON number")


def _valid_result_reply(
    reply: object,
    *,
    status: object,
    operation_id: str,
    material_digest: str,
) -> bool:
    expected_fields = {
        "status",
        "code",
        "message",
        "provenance",
    }
    if status == "candidate_ready":
        expected_fields.update({"display_name_zh", "summary_zh"})
    if not isinstance(reply, Mapping) or set(reply) != expected_fields:
        return False
    code = reply.get("code")
    message = reply.get("message")
    provenance = reply.get("provenance")
    return (
        reply.get("status") == status
        and type(code) is str
        and bool(code.strip())
        and type(message) is str
        and bool(message.strip())
        and (
            status != "candidate_ready"
            or (
                type(reply.get("display_name_zh")) is str
                and bool(reply.get("display_name_zh").strip())
                and type(reply.get("summary_zh")) is str
                and bool(reply.get("summary_zh").strip())
            )
        )
        and isinstance(provenance, Mapping)
        and provenance.get("operation_id") == operation_id
        and provenance.get("material_digest") == material_digest
        and type(provenance.get("job_id")) is str
        and bool(provenance.get("job_id").strip())
        and type(provenance.get("job_key")) is str
        and bool(provenance.get("job_key").strip())
    )


def _valid_evidence(
    evidence: object,
    *,
    request: Mapping[str, Any],
    provenance: Mapping[str, Any],
    verified: bool,
    expected_source_digest: object = None,
) -> bool:
    if not isinstance(evidence, Mapping) or set(evidence) != {
        "manifest_digest",
        "href",
        "candidate_code_digest",
        "candidate_code",
        "candidate_code_href",
        "qlib_receipt_digest",
        "qlib_receipt_href",
        "platform_receipt_digest",
        "platform_receipt_href",
        "comparison_digest",
        "comparison_href",
        "comparison",
        "cost_model",
        "failed_phase",
        "failure_code",
        "dsr",
        "verification_gates",
        "performance",
    }:
        return False
    digest = evidence.get("manifest_digest")
    href = evidence.get("href")
    if (
        type(digest) is not str
        or _DIGEST_RE.fullmatch(digest) is None
        or href
        != f"/api/assistant/remote/evidence/{request.get('operation_id')}/{digest}"
        or provenance.get("evidence_manifest_digest") != digest
        or provenance.get("evidence_href") != href
    ):
        return False
    if not verified:
        return (
            type(evidence.get("failed_phase")) is str
            and type(evidence.get("failure_code")) is str
        )
    gates = evidence.get("verification_gates")
    dsr = evidence.get("dsr")
    cost_gate = gates.get("cost_sensitivity") if isinstance(gates, Mapping) else None
    max_correlation = (
        gates.get("max_hung_correlation") if isinstance(gates, Mapping) else None
    )
    performance = evidence.get("performance")
    candidate_code = evidence.get("candidate_code")
    candidate_code_digest = evidence.get("candidate_code_digest")
    if type(candidate_code) is not str:
        return False
    try:
        observed_code_digest = hashlib.sha256(
            candidate_code.encode("utf-8", errors="strict")
        ).hexdigest()
    except UnicodeEncodeError:
        return False
    return (
        all(
            type(evidence.get(field)) is str
            and _DIGEST_RE.fullmatch(str(evidence.get(field))) is not None
            for field in (
                "candidate_code_digest",
                "qlib_receipt_digest",
                "platform_receipt_digest",
                "comparison_digest",
            )
        )
        and candidate_code_digest == expected_source_digest
        and bool(candidate_code.strip())
        and observed_code_digest == candidate_code_digest
        and evidence.get("candidate_code_href") == f"{href}#candidate-code"
        and evidence.get("qlib_receipt_href") == f"{href}#qlib-receipt"
        and evidence.get("platform_receipt_href") == f"{href}#platform-receipt"
        and evidence.get("comparison_href") == f"{href}#comparison"
        and isinstance(evidence.get("comparison"), Mapping)
        and isinstance(evidence.get("cost_model"), Mapping)
        and isinstance(dsr, Mapping)
        and dsr.get("passed") is True
        and isinstance(gates, Mapping)
        and gates.get("dsr") == dsr
        and isinstance(cost_gate, Mapping)
        and cost_gate.get("passed") is True
        and (
            max_correlation is None
            or (
                type(max_correlation) in {int, float}
                and math.isfinite(float(max_correlation))
                and -1.0 <= float(max_correlation) <= 0.7
            )
        )
        and isinstance(performance, Mapping)
        and type(performance.get("n_periods")) is int
        and performance.get("n_periods") >= 20
        and type(performance.get("window_start")) is str
        and type(performance.get("window_end")) is str
    )


def _valid_projection(
    projection: object,
    *,
    request: Mapping[str, Any],
    terminal_only: bool,
) -> bool:
    if not isinstance(projection, Mapping):
        return False
    outcome = projection.get("outcome")
    status = projection.get("status")
    terminal = projection.get("terminal")
    expected_state = {
        "queued": ("queued", False),
        "running": ("running", False),
        "verified_candidate": ("candidate_ready", True),
        "failed": ("failed", True),
    }
    state_valid = (
        status == "outcome_unknown"
        and outcome == "outcome_unknown"
        and type(terminal) is bool
    ) or expected_state.get(outcome) == (status, terminal)
    if terminal_only and outcome not in _OUTCOMES:
        state_valid = False
    expected_fields = _PROJECTION_BASE_FIELDS
    if outcome == "verified_candidate":
        expected_fields = expected_fields | _PROJECTION_CANDIDATE_FIELDS
    reply = projection.get("result_reply")
    request_id = projection.get("request_id")
    job_id = projection.get("job_id")
    job_key = projection.get("job_key")
    common_valid = (
        set(projection) == expected_fields
        and projection.get("contract") == _PROJECTION_CONTRACT
        and projection.get("operation_id") == request.get("operation_id")
        and projection.get("material_digest") == request.get("material_digest")
        and all(projection.get(key) == request.get(key) for key in _SELECTOR_FIELDS)
        and type(request_id) is str
        and bool(request_id.strip())
        and type(job_id) is str
        and bool(job_id.strip())
        and type(job_key) is str
        and bool(job_key.strip())
        and state_valid
        and _valid_result_reply(
            reply,
            status=status,
            operation_id=str(request.get("operation_id")),
            material_digest=str(request.get("material_digest")),
        )
    )
    if not common_valid or not isinstance(reply, Mapping):
        return False
    provenance = reply.get("provenance")
    if not isinstance(provenance, Mapping):
        return False
    if provenance.get("job_id") != job_id or provenance.get("job_key") != job_key:
        return False
    if terminal is True:
        if not _valid_evidence(
            projection.get("evidence"),
            request=request,
            provenance=provenance,
            verified=outcome == "verified_candidate",
            expected_source_digest=projection.get("source_digest"),
        ):
            return False
    elif (
        projection.get("evidence") is not None
        or provenance.get("evidence_manifest_digest") is not None
        or provenance.get("evidence_href") is not None
    ):
        return False
    reply_code = reply.get("code")
    candidate_reply = type(reply_code) is str and (
        reply_code in {"verified_candidate_ready", "paper_running"}
        or re.fullmatch(r"paper_activation_failed:[a-z0-9_]+", reply_code) is not None
    )
    if outcome == "verified_candidate":
        candidate_id = projection.get("candidate_id")
        source_digest = projection.get("source_digest")
        return (
            candidate_reply
            and type(candidate_id) is str
            and bool(candidate_id.strip())
            and type(source_digest) is str
            and _DIGEST_RE.fullmatch(source_digest) is not None
            and provenance.get("candidate_id") == candidate_id
            and provenance.get("source_digest") == source_digest
        )
    return (
        type(reply_code) is str
        and not candidate_reply
        and "candidate_id" not in provenance
        and "source_digest" not in provenance
    )


class ChatResearchError(ValueError):
    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code
        self.message = message


class PlatformResearchPort(Protocol):
    def enqueue(self, request: Mapping[str, Any]) -> Mapping[str, Any]: ...


class SubprocessPlatformResearchPort:
    """Dispatch once and return the durable queued projection immediately."""

    def __init__(
        self,
        *,
        command_prefix: Sequence[str],
        command_runner: Callable[
            ..., subprocess.CompletedProcess[str]
        ] = subprocess.run,
        cwd: str | Path | None = None,
        env: Mapping[str, str] | None = None,
    ) -> None:
        if not command_prefix:
            raise ValueError("invalid Platform research port configuration")
        self._command_prefix = list(command_prefix)
        self._command_runner = command_runner
        self._cwd = None if cwd is None else str(Path(cwd).resolve())
        self._env = None if env is None else dict(env)

    def enqueue(self, request: Mapping[str, Any]) -> Mapping[str, Any]:
        dispatch_argv = [*self._command_prefix, "research"]
        dispatch_input = json.dumps(
            dict(request),
            ensure_ascii=False,
            allow_nan=False,
            sort_keys=True,
            separators=(",", ":"),
        )
        projection = self._invoke(dispatch_argv, input_text=dispatch_input)
        self._validate_observation_binding(
            projection,
            request=request,
        )
        return projection

    def _invoke(
        self,
        argv: list[str],
        *,
        input_text: str | None = None,
    ) -> Mapping[str, Any]:
        try:
            kwargs: dict[str, Any] = {
                "input": input_text,
                "capture_output": True,
                "text": True,
                "timeout": 30.0,
                "check": False,
            }
            if self._cwd is not None:
                kwargs["cwd"] = self._cwd
            if self._env is not None:
                kwargs["env"] = self._env
            result = self._command_runner(argv, **kwargs)
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise ChatResearchError(
                "chat_research_platform_unavailable",
                "Platform research port is unavailable",
            ) from exc
        stdout = result.stdout
        if type(stdout) is not str or len(stdout) > 64_000:
            raise ChatResearchError(
                "chat_research_platform_unavailable",
                "Platform research port is unavailable",
            )
        try:
            document = json.loads(
                stdout,
                object_pairs_hook=_unique_json_object,
                parse_constant=_reject_json_constant,
            )
        except (
            _ProjectionJsonError,
            json.JSONDecodeError,
            ValueError,
            RecursionError,
        ) as exc:
            raise ChatResearchError(
                "chat_research_platform_unavailable",
                "Platform research port returned invalid JSON",
            ) from exc
        if not isinstance(document, Mapping):
            raise ChatResearchError(
                "chat_research_platform_unavailable",
                "Platform research port returned invalid JSON",
            )
        if result.returncode != 0:
            if document == {"ok": False, "code": "research_formula_unsupported"}:
                raise ChatResearchError(
                    "research_formula_unsupported",
                    "当前支持日线 OHLCV 的 Qlib 因子表达式；给定规则暂不能表达，"
                    "未创建研究任务。请保留原策略，补充可执行公式，勿替换成其他因子。",
                )
            raise ChatResearchError(
                "chat_research_platform_unavailable",
                "Platform research port is unavailable",
            )
        return document

    @staticmethod
    def _validate_observation_binding(
        projection: Mapping[str, Any],
        *,
        request: Mapping[str, Any],
    ) -> None:
        if not _valid_projection(projection, request=request, terminal_only=False):
            raise ChatResearchError(
                "chat_research_projection_mismatch", "terminal projection mismatch"
            )


class ChatResearchCoordinator:
    def __init__(
        self,
        *,
        platform: PlatformResearchPort,
        selectors: Mapping[str, str],
    ) -> None:
        self._platform = platform
        self._selectors = dict(selectors)

    def coordinate(self, document: Mapping[str, Any]) -> dict[str, Any]:
        if not isinstance(document, Mapping) or not set(document).issubset(
            _REQUEST_FIELDS
        ):
            raise ChatResearchError(
                "chat_research_invalid_request", "request fields are invalid"
            )
        if any(
            type(document.get(key)) is not str
            or document.get(key) != self._selectors.get(key)
            for key in _SELECTOR_FIELDS
        ):
            raise ChatResearchError(
                "chat_research_selector_mismatch", "runtime selector mismatch"
            )
        note = document.get("note")
        formula = document.get("formula")
        universe = document.get("universe")
        missing_fields = document.get("missing_fields")
        if (
            ("note" in document and type(note) is not str)
            or ("formula" in document and type(formula) is not str)
            or ("universe" in document and type(universe) is not list)
            or (
                type(universe) is list
                and any(
                    type(symbol) is not str or not symbol.strip() for symbol in universe
                )
            )
            or (
                "missing_fields" in document
                and (
                    type(missing_fields) is not list
                    or not missing_fields
                    or any(type(value) is not str for value in missing_fields)
                    or len(set(missing_fields)) != len(missing_fields)
                    or any(
                        value not in {"note", "formula", "universe"}
                        for value in missing_fields
                    )
                )
            )
        ):
            raise ChatResearchError(
                "chat_research_invalid_request", "research material is invalid"
            )
        if (
            not note
            or not note.strip()
            or not formula
            or not formula.strip()
            or not universe
        ):
            observed_missing = [
                name
                for name, missing in (
                    ("note", not isinstance(note, str) or not note.strip()),
                    ("formula", not isinstance(formula, str) or not formula.strip()),
                    ("universe", not universe),
                )
                if missing
            ]
            if isinstance(missing_fields, list) and set(missing_fields) != set(
                observed_missing
            ):
                raise ChatResearchError(
                    "chat_research_invalid_request",
                    "missing material fields do not match the material",
                )
            labels = {
                "note": "研究说明（note）",
                "formula": "可执行公式（formula）",
                "universe": "有顺序的标的列表（universe）",
            }
            return {
                "contract": _CONTRACT,
                "ok": True,
                "status": "needs_input",
                "missing_fields": observed_missing,
                "question": f"请补充{'、'.join(labels[name] for name in observed_missing)}。",
            }
        note = note.strip()
        formula = formula.strip()
        universe = [symbol.strip().upper() for symbol in universe]
        if len(set(universe)) != len(universe):
            raise ChatResearchError(
                "chat_research_invalid_request", "research material is invalid"
            )
        material = {"note": note, "formula": formula, "universe": universe}
        try:
            material_bytes = json.dumps(
                material,
                ensure_ascii=False,
                allow_nan=False,
                sort_keys=True,
                separators=(",", ":"),
            ).encode("utf-8", errors="strict")
        except UnicodeEncodeError as exc:
            raise ChatResearchError(
                "chat_research_invalid_request", "research material is invalid"
            ) from exc
        material_digest = hashlib.sha256(material_bytes).hexdigest()
        operation_id = hashlib.sha256(
            json.dumps(
                {
                    "contract": _OPERATION_ID_CONTRACT,
                    "hermes_session_id": document["hermes_session_id"],
                    "material_digest": material_digest,
                    "platform_session_id": document["platform_session_id"],
                },
                ensure_ascii=True,
                allow_nan=False,
                sort_keys=True,
                separators=(",", ":"),
            ).encode("utf-8", errors="strict")
        ).hexdigest()
        request = {key: document[key] for key in _SELECTOR_FIELDS}
        request.update(material)
        request.update(
            {"material_digest": material_digest, "operation_id": operation_id}
        )
        projection = self._platform.enqueue(request)
        self._validate_projection(
            projection,
            request=request,
            terminal_only=False,
        )
        outcome = projection.get("outcome")
        result = {
            "contract": _CONTRACT,
            "ok": outcome in {"queued", "running", "verified_candidate"},
            "status": outcome,
            "operation_id": operation_id,
            "material_digest": material_digest,
            "result_reply": projection["result_reply"],
        }
        if outcome == "verified_candidate":
            result.update(
                {
                    "candidate_id": projection["candidate_id"],
                    "source_digest": projection["source_digest"],
                }
            )
        return result

    @staticmethod
    def _validate_projection(
        projection: Mapping[str, Any],
        *,
        request: Mapping[str, Any],
        terminal_only: bool = True,
    ) -> None:
        if not _valid_projection(
            projection,
            request=request,
            terminal_only=terminal_only,
        ):
            raise ChatResearchError(
                "chat_research_projection_mismatch", "terminal projection mismatch"
            )
