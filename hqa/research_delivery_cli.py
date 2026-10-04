"""Offline research-delivery CLI; all outputs go to a new explicit directory."""

from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import sys

from hqa.research_delivery import (
    DeliveryError,
    attempts_from_delivery,
    freeze_research_budget,
    inspect_delivery_zip,
    plan_weekly_convergence,
    plan_verified_public_pilot,
    read_json_bytes,
    reconcile_snapshots,
    write_new_bundle,
    write_public_pilot_week,
)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="hqa-research-delivery")
    actions = parser.add_subparsers(dest="action", required=True)
    for name in ("audit-package", "weekly"):
        sub = actions.add_parser(name)
        sub.add_argument("--zip", type=Path, required=True)
        sub.add_argument("--expect-sha")
        sub.add_argument("--output", type=Path, required=True)
        if name == "weekly":
            sub.add_argument("--week", required=True)
            sub.add_argument("--max-backtests", type=int, default=6)
            sub.add_argument("--per-direction", type=int, default=2)
            sub.add_argument("--local-evidence", type=Path)
            sub.add_argument("--budget", type=Path)
    budget_parser = actions.add_parser("freeze-budget")
    budget_parser.add_argument("--directions", type=Path, required=True)
    budget_parser.add_argument("--max-backtests", type=int, required=True)
    budget_parser.add_argument("--week", required=True)
    budget_parser.add_argument("--output", type=Path, required=True)
    public = actions.add_parser("weekly-public-pilot")
    public.add_argument("--bundle", type=Path, required=True)
    public.add_argument("--expect-sha", required=True)
    public.add_argument("--budget", type=Path, required=True)
    public.add_argument("--output", type=Path, required=True)
    sync = actions.add_parser("reconcile")
    sync.add_argument("--local", type=Path, required=True)
    sync.add_argument("--acknowledgement", type=Path, required=True)
    sync.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        if args.action == "weekly-public-pilot":
            docs = plan_verified_public_pilot(
                args.bundle,
                expected_manifest_sha256=args.expect_sha,
                budget=read_json_bytes(args.budget.read_bytes()),
            )
            receipt = write_public_pilot_week(args.output, docs)
            state = (
                "validated_bounded_compute_plan"
                if docs["weekly-plan.json"]["compute_allocation_validated"]
                else "data_build"
            )
        elif args.action == "freeze-budget":
            result = freeze_research_budget(
                read_json_bytes(args.directions.read_bytes()),
                total_backtests=args.max_backtests,
                week=args.week,
            )
            receipt = write_new_bundle(args.output, {"budget.json": result})
            state = "frozen_research_compute_only"
        elif args.action == "reconcile":
            result = reconcile_snapshots(
                read_json_bytes(args.local.read_bytes()),
                read_json_bytes(args.acknowledgement.read_bytes()),
            )
            receipt = write_new_bundle(args.output, {"reconciliation.json": result})
            state = result["status"]
        else:
            delivery = inspect_delivery_zip(args.zip, expected_sha256=args.expect_sha)
            attempts = attempts_from_delivery(delivery)
            docs = {"delivery.json": delivery, "all-attempts.json": attempts}
            state = delivery["data_status"]
            if args.action == "weekly":
                budget = (
                    read_json_bytes(args.budget.read_bytes())
                    if args.budget
                    else freeze_research_budget(
                        {name: args.per_direction for name in delivery["cards"]},
                        total_backtests=args.max_backtests,
                        week=args.week,
                    )
                )
                if budget["week"] != args.week:
                    raise DeliveryError("budget_week_mismatch")
                evidence = None
                if args.local_evidence:
                    raw = args.local_evidence.read_bytes()
                    evidence = read_json_bytes(raw)
                    docs["local-evidence.json"] = evidence
                    docs["local-evidence-source.json"] = {
                        "path": str(args.local_evidence.resolve()),
                        "sha256": hashlib.sha256(raw).hexdigest(),
                    }
                plan = plan_weekly_convergence(
                    delivery, attempts, budget, local_evidence=evidence
                )
                docs.update({"budget.json": budget, "weekly-plan.json": plan})
            receipt = write_new_bundle(args.output, docs)
        print(
            json.dumps(
                {"ok": True, "action": args.action, "status": state, **receipt},
                ensure_ascii=False,
                sort_keys=True,
            )
        )
        return 0
    except (DeliveryError, OSError, ValueError, KeyError, TypeError) as exc:
        print(
            json.dumps(
                {
                    "ok": False,
                    "action": args.action,
                    "error": str(exc),
                    "error_type": type(exc).__name__,
                },
                ensure_ascii=False,
                sort_keys=True,
            )
        )
        return 2


if __name__ == "__main__":
    sys.exit(main())
