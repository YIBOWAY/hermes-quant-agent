from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest

from hqa.intent_payload_crypto import CryptoFailure

REPO = Path(__file__).resolve().parent.parent
WRAPPER = REPO / "scripts" / "hermes" / "hqa-intent-payload-reconcile.sh"


def _research_request(kind: str, client_intent_id: str) -> dict[str, object]:
    return {
        "schema_version": "2.0",
        "kind": kind,
        "owner_id": "owner-1",
        "workspace_id": "workspace:managed-1",
        "session_id": "session:managed-1",
        "client_intent_id": client_intent_id,
        "provider_policy": {"route": "managed-default"},
        "prompt": "private retention prompt",
        "ttl_days": 1,
    }


def _finish_planning_attempt(workflow, accepted: dict[str, object], prefix: str):
    from hqa.workflow_contract import (
        CompleteAttempt,
        ConfirmPlan,
        ObserveProviderEvidence,
        ObserveRun,
        ObserveSubmission,
        ProposePlan,
        RequestPlanConfirmation,
    )

    task_ref = accepted["task_ref"]
    attempt_ref = accepted["attempt_ref"]
    receipt = workflow.apply(
        ObserveSubmission(
            prefix + "-submit",
            task_ref,
            accepted["task_version"],
            attempt_ref,
            "command:" + prefix,
        )
    )
    receipt = workflow.apply(
        ObserveRun(
            prefix + "-run",
            task_ref,
            receipt.task_version,
            attempt_ref,
            "command:" + prefix,
            "run:" + prefix,
        )
    )
    receipt = workflow.apply(
        ObserveProviderEvidence(
            prefix + "-provider",
            task_ref,
            receipt.task_version,
            attempt_ref,
            "run:" + prefix,
            "provider-evidence:" + prefix,
        )
    )
    plan_digest = "d" * 64
    receipt = workflow.apply(
        ProposePlan(
            prefix + "-plan",
            task_ref,
            receipt.task_version,
            1,
            plan_digest,
            "run:" + prefix,
            False,
        )
    )
    receipt = workflow.apply(
        RequestPlanConfirmation(
            prefix + "-request-plan",
            task_ref,
            receipt.task_version,
            1,
            plan_digest,
        )
    )
    receipt = workflow.apply(
        CompleteAttempt(
            prefix + "-complete-plan",
            task_ref,
            receipt.task_version,
            attempt_ref,
            "completed",
            "run:" + prefix,
            "provider-evidence:" + prefix,
        )
    )
    return workflow.apply(
        ConfirmPlan(
            prefix + "-confirm-plan",
            task_ref,
            receipt.task_version,
            1,
            plan_digest,
            "Reviewed exact plan.",
        )
    )


def _finish_research_task(workflow, continued: dict[str, object], prefix: str):
    from hqa.workflow_contract import (
        CompleteAttempt,
        CompleteTask,
        LinkResult,
        ObserveProviderEvidence,
        ObserveRun,
        ObserveSubmission,
    )

    task_ref = continued["task_ref"]
    attempt_ref = continued["attempt_ref"]
    receipt = workflow.apply(
        ObserveSubmission(
            prefix + "-submit",
            task_ref,
            continued["task_version"],
            attempt_ref,
            "command:" + prefix,
        )
    )
    receipt = workflow.apply(
        ObserveRun(
            prefix + "-run",
            task_ref,
            receipt.task_version,
            attempt_ref,
            "command:" + prefix,
            "run:" + prefix,
        )
    )
    receipt = workflow.apply(
        ObserveProviderEvidence(
            prefix + "-provider",
            task_ref,
            receipt.task_version,
            attempt_ref,
            "run:" + prefix,
            "provider-evidence:" + prefix,
        )
    )
    receipt = workflow.apply(
        LinkResult(
            prefix + "-result",
            task_ref,
            receipt.task_version,
            attempt_ref,
            "run:" + prefix,
            "result:" + prefix,
        )
    )
    receipt = workflow.apply(
        CompleteAttempt(
            prefix + "-complete-attempt",
            task_ref,
            receipt.task_version,
            attempt_ref,
            "completed",
            "run:" + prefix,
            "provider-evidence:" + prefix,
        )
    )
    return workflow.apply(
        CompleteTask(
            prefix + "-complete-task",
            task_ref,
            receipt.task_version,
            "completed",
            "run:" + prefix,
            "provider-evidence:" + prefix,
        )
    )


def test_empty_retention_pass_is_silent_and_does_not_invoke_crypto(
    tmp_path: Path,
) -> None:
    helper = tmp_path / "secure" / "hqa-intent-payload-crypto"
    helper.parent.mkdir(mode=0o700)
    helper.write_text("#!/bin/bash\nexit 97\n", encoding="utf-8")
    helper.chmod(0o700)
    environment = dict(
        os.environ,
        HQA_INTENT_PAYLOAD_DIR=str(tmp_path / "intent-payloads-v2"),
        HQA_INTENT_PAYLOAD_CRYPTO_HELPER=str(helper),
    )

    result = subprocess.run(
        [sys.executable, "-m", "hqa.intent_retention_cli"],
        cwd=REPO,
        env=environment,
        text=True,
        capture_output=True,
        timeout=10,
    )

    assert result.returncode == 0, result.stderr
    assert result.stdout == ""
    assert result.stderr == ""


def test_retention_wrapper_is_a_fixed_no_agent_adapter() -> None:
    body = WRAPPER.read_text(encoding="utf-8")

    assert "cd __HQA_REPO_DIR__" in body
    assert "exec python3 -m hqa.intent_retention_cli" in body
    assert '"$#" -ne 0' in body
    assert '"$@"' not in body
    assert "hermes " not in body
    assert "quant-system" not in body


@pytest.mark.parametrize(
    ("crypto_code", "expected_status", "retryable"),
    (
        ("crypto_helper_timeout", 1, True),
        ("keychain_unavailable", 1, True),
        ("crypto_helper_insecure", 2, False),
        ("crypto_platform_unsupported", 2, False),
        ("key_corrupt", 2, False),
    ),
)
def test_retention_crypto_errors_have_stable_retry_classification(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    crypto_code: str,
    expected_status: int,
    retryable: bool,
) -> None:
    import json

    import hqa.intent_retention_cli as retention_cli

    def fail_store():
        raise CryptoFailure(crypto_code, "redacted")

    monkeypatch.setattr(retention_cli, "_store", fail_store)

    assert retention_cli.main([]) == expected_status
    emitted = json.loads(capsys.readouterr().out)
    assert emitted["error"]["code"] == crypto_code
    assert emitted["error"]["retryable"] is retryable
