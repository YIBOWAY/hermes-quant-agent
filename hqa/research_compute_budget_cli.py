"""Optional bounded intake coordinator; never run-once, policy edits or paper calls.

init invokes the fixed local price-pilot verifier, not a supplied success JSON.
submit only adds a quota check before the already policy-controlled intake, and
retries only an unsettled dispatch: a refused attempt is never re-sent.
sync uses show (read only), retaining failures and uncertain dispatch outcomes.
"""

from __future__ import annotations

import argparse
from datetime import datetime
import json
from pathlib import Path
import subprocess
from zoneinfo import ZoneInfo

from hqa.research_compute_budget import ComputeBudget, BudgetError
from hqa.research_delivery import (
    DeliveryError,
    plan_verified_public_pilot,
    read_json_bytes,
)


def _intake(action: str, *, proposal=None, job_id=None):
    wrapper = Path.home() / ".hermes/scripts/hqa-research-intake.sh"
    if not wrapper.is_file() or action not in {"submit", "show"}:
        raise BudgetError("fixed_intake_wrapper_unavailable")
    args = ["bash", str(wrapper), action]
    if action == "show":
        if not isinstance(job_id, str) or not job_id.startswith("intake-"):
            raise BudgetError("intake_job_id_required")
        args.extend([job_id, "--compact"])
    try:
        result = subprocess.run(
            args,
            input=json.dumps(proposal, ensure_ascii=False)
            if proposal is not None
            else None,
            capture_output=True,
            text=True,
            check=False,
            timeout=180,
        )
    except subprocess.TimeoutExpired as exc:
        raise BudgetError("intake_submission_outcome_unknown") from exc
    if len(result.stdout.encode()) > 2 * 1024 * 1024:
        raise BudgetError("intake_response_too_large")
    response = read_json_bytes(result.stdout.encode())
    if (
        not isinstance(response, dict)
        or response.get("contract") != "hqa.external_research_intake/v1"
        or response.get("action") != action
        or (action == "show" and response.get("projection") != "compact_intake_job/v1")
    ):
        raise BudgetError("intake_response_unbound")
    return response


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--store", required=True, type=Path)
    sub = parser.add_subparsers(dest="action", required=True)
    init = sub.add_parser("init")
    init.add_argument("--bundle", type=Path, required=True)
    init.add_argument("--expect-manifest", required=True)
    init.add_argument("--budget", type=Path, required=True)
    submit = sub.add_parser("submit")
    submit.add_argument("--direction", required=True)
    submit.add_argument("--proposal", type=Path, required=True)
    sub.add_parser("sync")
    sub.add_parser("report")
    args = parser.parse_args(argv)
    book = ComputeBudget(args.store)
    try:
        if args.action == "init":
            # Never consume a caller-supplied plan or a passed/checks document.
            docs = plan_verified_public_pilot(
                args.bundle,
                expected_manifest_sha256=args.expect_manifest,
                budget=read_json_bytes(args.budget.read_bytes()),
            )
            book.initialize_verified_plan(
                docs["weekly-plan.json"], verifier_receipt=docs["local-evidence.json"]
            )
        elif args.action == "submit":
            proposal = read_json_bytes(args.proposal.read_bytes())
            week = datetime.now(ZoneInfo("Asia/Shanghai")).strftime("%G-W%V")
            item = book.reserve(args.direction, proposal, week=week)
            if item["submission"] == "rejected":
                # The ledger keeps the refusal, so an acceptance of the same
                # payload could not be recorded; do not create that platform job.
                print(
                    json.dumps(
                        {
                            "ok": False,
                            "action": args.action,
                            "error": "intake_already_rejected",
                            "report": book.report(),
                        },
                        ensure_ascii=False,
                    )
                )
                return 2
            if item["job_id"] is None:
                try:
                    response = _intake("submit", proposal=proposal)
                    outcome = (
                        "submitted"
                        if response.get("job_id")
                        else (
                            "unknown"
                            if response.get("status") == "outcome_unknown"
                            else "rejected"
                        )
                    )
                    book.note_submission(
                        item["attempt_id"], outcome=outcome, response=response
                    )
                    if outcome != "submitted":
                        print(
                            json.dumps(
                                {
                                    "ok": False,
                                    "action": args.action,
                                    "error": "intake_" + outcome,
                                    "report": book.report(),
                                },
                                ensure_ascii=False,
                            )
                        )
                        return 2
                except (BudgetError, DeliveryError, OSError, ValueError) as exc:
                    book.note_submission(
                        item["attempt_id"],
                        outcome="unknown",
                        response={"error": type(exc).__name__ + ":" + str(exc)},
                    )
                    raise
        elif args.action == "sync":
            # A temporarily unavailable row keeps its old state and gains no
            # claim of freshness; do not turn failed reads into empty jobs.
            errors = []
            for item in book.report().get("attempts", []):
                if not item["job_id"]:
                    continue
                try:
                    book.note_verified_sync(
                        item["attempt_id"], _intake("show", job_id=item["job_id"])
                    )
                except (BudgetError, DeliveryError, OSError, ValueError) as exc:
                    errors.append({"attempt_id": item["attempt_id"], "error": str(exc)})
            if errors:
                print(
                    json.dumps(
                        {"ok": False, "errors": errors, "report": book.report()},
                        ensure_ascii=False,
                    )
                )
                return 2
        report = book.report()
        print(
            json.dumps(
                {"ok": True, "action": args.action, "report": report},
                ensure_ascii=False,
            )
        )
        return 0
    except (
        BudgetError,
        DeliveryError,
        OSError,
        ValueError,
        KeyError,
        TypeError,
    ) as exc:
        print(
            json.dumps(
                {"ok": False, "action": args.action, "error": str(exc)},
                ensure_ascii=False,
            )
        )
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
