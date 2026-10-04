"""Compute-slot accounting around the existing intake; never funding authority.

Slots are consumed before dispatch, including failures and uncertain outcomes.
Retries of the same proposal consume one slot. A slot, an accepted job and a
recorded validation are different facts. This module cannot execute a model,
backtest, paper cycle, or change intake policy. The CLI initializes plans only
through the fixed local research-delivery verifier.

Unit convention: one reserved slot is one proposal, so the plan's
`backtest_budget` / `allocated_backtests` caps are consumed as proposal counts.
A single accepted proposal carrying a baseline is expanded by the fixed platform
intake into a baseline and an augmented plan, each validated independently, so
the worst-case validation count is VALIDATIONS_PER_PROPOSAL per reserved slot.
"""

from __future__ import annotations

from contextlib import contextmanager
from datetime import UTC, datetime
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile

from hqa.research_delivery import digest, read_json_bytes


# A proposal with a non-empty baseline is expanded by the platform intake into a
# "baseline" and an "augmented" plan, and each plan is validated separately. The
# ledger counts proposals, so the worst case for one reserved slot is this many
# validations; every reservation record carries the factor it was written under.
VALIDATIONS_PER_PROPOSAL = 2


class BudgetError(ValueError):
    pass


def _plan(value):
    if digest({k: v for k, v in value.items() if k != "plan_digest"}) != value.get(
        "plan_digest"
    ):
        raise BudgetError("plan_digest_mismatch")
    if (
        value.get("schema_version") != "hqa.verified_weekly_research_plan/v1"
        or value.get("compute_allocation_validated") is not True
        or value.get("authority") != "validated_bounded_compute_plan"
        or any(
            value.get(k) is not False
            for k in (
                "execution_authorized",
                "queue_authority",
                "capital_authority",
                "standing_research_authority",
            )
        )
    ):
        raise BudgetError("verified_compute_plan_required")
    rows = value.get("decisions", [])
    names = [r.get("direction") for r in rows]
    if (
        not rows
        or len(names) != len(set(names))
        or any(not isinstance(n, str) or not n for n in names)
    ):
        raise BudgetError("plan_directions_invalid")
    if any(
        type(r.get("backtest_budget")) is not int
        or not 0 <= r["backtest_budget"] <= 100
        or (r["backtest_budget"] and r.get("action") != "continue")
        for r in rows
    ):
        raise BudgetError("plan_quota_invalid")
    if (
        type(value.get("allocated_backtests")) is not int
        or not 0 <= value["allocated_backtests"] <= 100
        or sum(r["backtest_budget"] for r in rows) != value["allocated_backtests"]
    ):
        raise BudgetError("plan_total_mismatch")


def _now():
    return datetime.now(UTC).isoformat()


def _job_id(proposal_id):
    return "intake-" + hashlib.sha256(proposal_id.encode()).hexdigest()[:24]


def _direction_row(decision: dict, attempts: list[dict]) -> dict:
    reserved = sum(a["direction"] == decision["direction"] for a in attempts)
    return {
        **decision,
        "reserved_slots": reserved,
        "worst_case_validations": VALIDATIONS_PER_PROPOSAL * reserved,
    }


def _updated(value):
    try:
        parsed = datetime.fromisoformat(value)
        if parsed.tzinfo is None:
            raise ValueError("timezone missing")
        return parsed
    except (TypeError, ValueError) as exc:
        raise BudgetError("sync_update_time_required") from exc


class ComputeBudget:
    def __init__(self, root: Path):
        self.root = Path(root).absolute()

    def _owner(self):
        for path in (self.root, self.root / "state.json", self.root / "lock"):
            if (
                path.is_symlink()
                or path.stat().st_uid != os.getuid()
                or path.stat().st_mode & 0o077
            ):
                raise BudgetError("budget_owner_or_permissions_invalid")

    def _read(self):
        self._owner()
        state = read_json_bytes((self.root / "state.json").read_bytes())
        if state.get("schema") != "hqa.compute_usage/v1":
            raise BudgetError("budget_schema_invalid")
        _plan(state["plan"])
        if digest({k: v for k, v in state.items() if k != "state_digest"}) != state.get(
            "state_digest"
        ):
            raise BudgetError("budget_state_digest_mismatch")
        attempts = state["attempts"]
        if len({x["attempt_id"] for x in attempts}) != len(attempts):
            raise BudgetError("budget_duplicate_attempt")
        if len({x["proposal"]["proposal_id"] for x in attempts}) != len(attempts):
            raise BudgetError("budget_duplicate_proposal")
        job_ids = [x["job_id"] for x in attempts if x["job_id"]]
        if len(set(job_ids)) != len(job_ids):
            raise BudgetError("budget_duplicate_job")
        for item in attempts:
            payload = digest(item["proposal"])
            if payload != item["payload_digest"] or item[
                "attempt_id"
            ] != "compute-" + digest(
                {
                    "plan_digest": state["plan"]["plan_digest"],
                    "payload_digest": payload,
                }
            ):
                raise BudgetError("budget_attempt_identity_mismatch")
            if item["job_id"] and item["job_id"] != _job_id(
                item["proposal"]["proposal_id"]
            ):
                raise BudgetError("budget_job_identity_mismatch")
        if any(
            a.get("validation_multiplier", VALIDATIONS_PER_PROPOSAL)
            != VALIDATIONS_PER_PROPOSAL
            for a in attempts
        ):
            raise BudgetError("budget_validation_multiplier_invalid")
        caps = {
            r["direction"]: r["backtest_budget"] for r in state["plan"]["decisions"]
        }
        # Caps and reservations are both counted in proposals, never validations.
        if any(x["direction"] not in caps for x in attempts) or any(
            sum(x["direction"] == name for x in attempts) > cap
            for name, cap in caps.items()
        ):
            raise BudgetError("budget_persisted_overrun")
        return state

    def _write(self, state):
        state["state_digest"] = digest(
            {k: v for k, v in state.items() if k != "state_digest"}
        )
        raw = json.dumps(
            state, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False
        )
        descriptor, temporary = tempfile.mkstemp(prefix=".state-", dir=self.root)
        try:
            with os.fdopen(descriptor, "w") as handle:
                handle.write(raw + "\n")
                handle.flush()
                os.fsync(handle.fileno())
            os.replace(temporary, self.root / "state.json")
            directory = os.open(self.root, os.O_RDONLY)
            try:
                os.fsync(directory)
            finally:
                os.close(directory)
        finally:
            Path(temporary).unlink(missing_ok=True)

    @contextmanager
    def _locked(self):
        self._owner()
        with (self.root / "lock").open("r+b") as handle:
            fcntl.flock(handle, fcntl.LOCK_EX)
            yield self._read()

    def initialize_verified_plan(self, value: dict, *, verifier_receipt: dict):
        """Internal caller has just invoked the fixed verifier; not a saved-claim CLI."""
        _plan(value)
        if self.root.exists():
            raise BudgetError("budget_already_initialized")
        self.root.mkdir(mode=0o700, parents=True, exist_ok=False)
        with (self.root / "lock").open("xb") as handle:
            os.chmod(handle.name, 0o600)
        self._write(
            {
                "schema": "hqa.compute_usage/v1",
                "plan": value,
                "verifier_receipt": verifier_receipt,
                "created_at": _now(),
                "attempts": [],
            }
        )
        return self.report()

    def reserve(self, direction: str, proposal: dict, *, week: str):
        if (
            not isinstance(proposal, dict)
            or not isinstance(proposal.get("proposal_id"), str)
            or not proposal["proposal_id"]
        ):
            raise BudgetError("proposal_identity_required")
        if len(json.dumps(proposal, ensure_ascii=False).encode()) > 65536:
            raise BudgetError("proposal_size_limit")
        payload_digest = digest(proposal)
        with self._locked() as state:
            if week != state["plan"]["week"]:
                raise BudgetError("budget_week_mismatch")
            previous = next(
                (
                    a
                    for a in state["attempts"]
                    if a["proposal"]["proposal_id"] == proposal["proposal_id"]
                ),
                None,
            )
            if previous:
                if previous["payload_digest"] != payload_digest:
                    raise BudgetError(
                        "proposal_id_payload_conflict_retry_original_package"
                    )
                if previous["direction"] != direction:
                    raise BudgetError("attempt_direction_changed")
                return previous
            cap = next(
                (
                    r["backtest_budget"]
                    for r in state["plan"]["decisions"]
                    if r["direction"] == direction and r["action"] == "continue"
                ),
                0,
            )
            if not cap:
                raise BudgetError("direction_not_allocated")
            if sum(a["direction"] == direction for a in state["attempts"]) >= cap:
                raise BudgetError("direction_budget_exhausted")
            item = {
                "attempt_id": "compute-"
                + digest(
                    {
                        "plan_digest": state["plan"]["plan_digest"],
                        "payload_digest": payload_digest,
                    }
                ),
                "direction": direction,
                "payload_digest": payload_digest,
                "proposal": proposal,
                "reserved_at": _now(),
                "validation_multiplier": VALIDATIONS_PER_PROPOSAL,
                "submission": "not_sent",
                "job_id": None,
                "canonical_payload_digest": None,
                "job_status": None,
                "outcome": None,
                "validation_recorded": False,
                "validation_available_now": False,
                "intake_updated_at": None,
                "duplicate_submission": False,
                "resolution": None,
                "events": [],
            }
            state["attempts"].append(item)
            self._write(state)
            return item

    def note_submission(self, attempt_id: str, *, outcome: str, response: dict):
        if outcome not in {"submitted", "rejected", "unknown"}:
            raise BudgetError("submission_outcome_invalid")
        with self._locked() as state:
            item = next(
                (a for a in state["attempts"] if a["attempt_id"] == attempt_id), None
            )
            if item is None:
                raise BudgetError("attempt_not_found")
            recorded = item["submission"]
            if recorded == "rejected" and outcome != "rejected":
                # A refusal is a settled fact about this dispatch; a later
                # acceptance for the same proposal_id cannot undo it.
                raise BudgetError("submission_outcome_monotonic_violation")
            if outcome == "submitted":
                job = response.get("job_id")
                canonical = response.get("payload_sha256")
                if (
                    job != _job_id(item["proposal"]["proposal_id"])
                    or response.get("proposal_id") != item["proposal"]["proposal_id"]
                ):
                    raise BudgetError("submission_job_identity_invalid")
                if not isinstance(canonical, str) or not re.fullmatch(
                    r"[0-9a-f]{64}", canonical
                ):
                    raise BudgetError("submission_payload_identity_required")
                if item["job_id"] not in {None, job} or item[
                    "canonical_payload_digest"
                ] not in {None, canonical}:
                    raise BudgetError("submission_identity_changed")
                if item["job_id"] is None:
                    # The first acceptance fixes the job and its provenance. Only
                    # an unsettled earlier dispatch can explain a job that already
                    # existed platform-side; a concurrent coordinator's duplicate
                    # response for the job this ledger created is not preexisting.
                    item.update(
                        job_id=job,
                        canonical_payload_digest=canonical,
                        duplicate_submission=bool(response.get("duplicate", False))
                        and recorded == "unknown",
                    )
            if item["job_id"] and outcome != "submitted":
                raise BudgetError("submitted_job_cannot_be_erased")
            if recorded == "unknown":
                if outcome == "submitted":
                    item["resolution"] = {
                        "from": "unknown",
                        "to": "submitted",
                        "at": _now(),
                        "prior_unknown_at": next(
                            (
                                event["at"]
                                for event in reversed(item["events"])
                                if event.get("outcome") == "unknown"
                            ),
                            None,
                        ),
                    }
                    item["submission"] = "submitted"
                # A later refusal or repeat uncertainty does not overwrite the
                # first uncertain dispatch: the platform may already hold a job,
                # so the row stays unknown and only the event log grows.
            else:
                item["submission"] = outcome
            item["events"].append(
                {
                    "kind": "submission",
                    "at": _now(),
                    "outcome": outcome,
                    "response_digest": digest(response),
                    "error": response.get("error"),
                }
            )
            self._write(state)
            return item

    def note_verified_sync(self, attempt_id: str, job: dict):
        """Consume a direct fixed intake show response, not a cloud success claim."""
        with self._locked() as state:
            item = next(
                (a for a in state["attempts"] if a["attempt_id"] == attempt_id), None
            )
            if (
                item is None
                or not item["job_id"]
                or job.get("job_id") != item["job_id"]
            ):
                raise BudgetError("sync_job_mismatch")
            if job.get("payload_sha256") != item["canonical_payload_digest"]:
                raise BudgetError("sync_payload_mismatch")
            if job.get("proposal_id") != item["proposal"]["proposal_id"]:
                raise BudgetError("sync_proposal_mismatch")
            stamp = _updated(job.get("updated_at"))
            prior = (
                _updated(item["intake_updated_at"])
                if item["intake_updated_at"]
                else None
            )
            if prior is not None and stamp < prior:
                raise BudgetError("sync_older_than_recorded")
            if prior == stamp and item["job_status"] != job.get("status"):
                raise BudgetError("sync_same_version_status_conflict")
            validated = any(
                isinstance(r, dict)
                and isinstance(r.get("validation_sha256"), str)
                and re.fullmatch(r"[0-9a-f]{64}", r["validation_sha256"])
                for r in job.get("results", [])
            )
            receipt_available = any(
                isinstance(r, dict)
                and isinstance(r.get("validation_sha256"), str)
                and re.fullmatch(r"[0-9a-f]{64}", r["validation_sha256"])
                and isinstance(r.get("diagnostics"), dict)
                and r["diagnostics"].get("status") == "available"
                and r["diagnostics"].get("binding")
                == "archived_validation_sha256_not_revalidation"
                for r in job.get("results", [])
            )
            item.update(
                job_status=job.get("status"),
                outcome=job.get("outcome"),
                validation_recorded=item["validation_recorded"] or bool(validated),
                validation_available_now=receipt_available,
                intake_updated_at=stamp.isoformat(),
                last_sync_at=_now(),
            )
            item["events"].append(
                {
                    "kind": "intake_sync",
                    "at": _now(),
                    # The digest attests the compact projection actually read, not the
                    # platform's full record; a change outside the projected fields does
                    # not change this digest.
                    "record_digest": digest(job),
                    "digest_scope": job.get("projection", "full_record"),
                    "status": job.get("status"),
                    "validation_recorded": bool(validated),
                }
            )
            self._write(state)
            return item

    def report(self):
        if not self.root.exists():
            return {
                "status": "not_initialized",
                "recorded_validation_jobs": None,
                "queue_authority": False,
                "capital_authority": False,
            }
        state = self._read()
        attempts = state["attempts"]
        rows = [{k: v for k, v in a.items() if k != "proposal"} for a in attempts]
        return {
            "status": "tracked",
            "schema": state["schema"],
            "week": state["plan"]["week"],
            "plan_digest": state["plan"]["plan_digest"],
            "state_digest": state["state_digest"],
            "reserved_slots": len(rows),
            "reserved_proposals": len(rows),
            "remaining_slots": state["plan"]["allocated_backtests"] - len(rows),
            "worst_case_validations": VALIDATIONS_PER_PROPOSAL * len(rows),
            "validations_per_proposal": VALIDATIONS_PER_PROPOSAL,
            "submitted_jobs": sum(bool(a["job_id"]) for a in rows),
            "preexisting_jobs_returned": sum(a["duplicate_submission"] for a in rows),
            "recorded_validation_jobs": sum(a["validation_recorded"] for a in rows),
            "terminal_jobs": sum(
                a["job_status"] in {"completed", "failed", "rejected"} for a in rows
            ),
            "unknown_submissions": sum(a["submission"] == "unknown" for a in rows),
            "resolved_unknown_submissions": sum(bool(a.get("resolution")) for a in rows),
            "resolved_unknown_attempts": [
                {
                    "attempt_id": a["attempt_id"],
                    "direction": a["direction"],
                    "resolution": a["resolution"],
                }
                for a in rows
                if a.get("resolution")
            ],
            "directions": [_direction_row(r, rows) for r in state["plan"]["decisions"]],
            "attempts": rows,
            "queue_authority": False,
            "capital_authority": False,
            "scope": "only_jobs_submitted_through_this_coordinator",
            "execution_evidence": "local_intake_recorded_validation_not_independent_engine_proof",
            "unmanaged_cloud_research_complete": False,
            "cloud_adoption_verified": False,
        }
