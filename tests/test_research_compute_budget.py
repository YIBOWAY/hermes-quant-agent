"""Sealed quota accounting tests: no installed wrapper or real intake calls."""

import hashlib
import json
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from zoneinfo import ZoneInfo

import pytest
from hqa.research_compute_budget import BudgetError, ComputeBudget
from hqa.research_delivery import digest


def plan():
    value = {
        "schema_version": "hqa.verified_weekly_research_plan/v1",
        "week": "2026-W38",
        "compute_allocation_validated": True,
        "authority": "validated_bounded_compute_plan",
        "execution_authorized": False,
        "queue_authority": False,
        "capital_authority": False,
        "standing_research_authority": False,
        "decisions": [
            {"direction": "A", "action": "continue", "backtest_budget": 2},
            {"direction": "B", "action": "archive", "backtest_budget": 0},
        ],
        "allocated_backtests": 2,
        "budget_digest": "a" * 64,
        "evidence_digest": "b" * 64,
    }
    value["plan_digest"] = digest(value)
    return value


def installed(tmp_path):
    book = ComputeBudget(tmp_path / "quota")
    book.initialize_verified_plan(plan(), verifier_receipt={"source": "sealed_test"})
    return book


def proposal(number):
    return {
        "proposal_id": f"item-{number}",
        "expression": "$close",
        "hypothesis": "sealed",
    }


JOB_ID = "intake-" + hashlib.sha256(b"item-1").hexdigest()[:24]


def test_same_proposal_id_cannot_consume_two_slots_with_different_serialization(
    tmp_path,
):
    book = installed(tmp_path)
    book.reserve("A", proposal(1), week="2026-W38")
    with pytest.raises(BudgetError, match="proposal_id_payload_conflict"):
        book.reserve("A", {**proposal(1), "strategy_spec": None}, week="2026-W38")
    assert book.report()["reserved_slots"] == 1


def test_submission_receipt_must_match_proposal_identity(tmp_path):
    book = installed(tmp_path)
    item = book.reserve("A", proposal(1), week="2026-W38")
    with pytest.raises(BudgetError, match="submission_job_identity_invalid"):
        book.note_submission(
            item["attempt_id"],
            outcome="submitted",
            response={
                "proposal_id": "unrelated",
                "job_id": "intake-unrelated",
                "payload_sha256": "c" * 64,
            },
        )
    assert book.report()["submitted_jobs"] == 0


def test_older_sync_cannot_erase_a_seen_validation_or_terminal_status(tmp_path):
    book = installed(tmp_path)
    item = book.reserve("A", proposal(1), week="2026-W38")
    book.note_submission(
        item["attempt_id"],
        outcome="submitted",
        response={
            "proposal_id": "item-1",
            "job_id": JOB_ID,
            "payload_sha256": "c" * 64,
        },
    )
    completed = {
        "proposal_id": "item-1",
        "job_id": JOB_ID,
        "payload_sha256": "c" * 64,
        "updated_at": "2026-09-20T10:00:00+00:00",
        "status": "completed",
        "results": [{"validation_sha256": "f" * 64}],
    }
    book.note_verified_sync(item["attempt_id"], completed)
    old = (book.root / "state.json").read_bytes()
    with pytest.raises(BudgetError, match="sync_older_than_recorded"):
        book.note_verified_sync(
            item["attempt_id"],
            {
                **completed,
                "updated_at": "2026-09-20T09:00:00+00:00",
                "status": "queued",
                "results": [],
            },
        )
    assert (book.root / "state.json").read_bytes() == old
    assert book.report()["recorded_validation_jobs"] == 1
    assert book.report()["terminal_jobs"] == 1


def test_listed_receipt_is_not_misrepresented_as_currently_readable(tmp_path):
    book = installed(tmp_path)
    item = book.reserve("A", proposal(1), week="2026-W38")
    book.note_submission(
        item["attempt_id"],
        outcome="submitted",
        response={
            "proposal_id": "item-1",
            "job_id": JOB_ID,
            "payload_sha256": "c" * 64,
        },
    )
    job = {
        "proposal_id": "item-1",
        "job_id": JOB_ID,
        "payload_sha256": "c" * 64,
        "updated_at": "2026-09-20T10:00:00+00:00",
        "status": "failed",
        "results": [
            {"validation_sha256": "f" * 64, "diagnostics": {"status": "unavailable"}}
        ],
    }
    book.note_verified_sync(item["attempt_id"], job)
    current = book.report()
    assert current["recorded_validation_jobs"] == 1
    assert current["attempts"][0]["validation_available_now"] is False
    job["results"][0]["diagnostics"] = {
        "status": "available",
        "binding": "archived_validation_sha256_not_revalidation",
    }
    book.note_verified_sync(item["attempt_id"], job)
    assert book.report()["attempts"][0]["validation_available_now"] is True


def test_missing_summary_is_read_only_and_unknown(tmp_path):
    book = ComputeBudget(tmp_path / "absent")
    result = book.report()
    assert result["status"] == "not_initialized"
    assert result["recorded_validation_jobs"] is None
    assert not book.root.exists()


def test_slot_reservation_is_idempotent_not_an_execution_or_capital_grant(tmp_path):
    book = installed(tmp_path)
    first = book.reserve("A", proposal(1), week="2026-W38")
    again = book.reserve("A", proposal(1), week="2026-W38")
    assert first == again
    result = book.report()
    assert result["reserved_slots"] == 1 and result["remaining_slots"] == 1
    assert result["recorded_validation_jobs"] == 0
    assert result["queue_authority"] is False and result["capital_authority"] is False
    with pytest.raises(BudgetError, match="direction_not_allocated"):
        book.reserve("B", proposal(2), week="2026-W38")


def test_parallel_requests_cannot_exceed_frozen_budget(tmp_path):
    book = installed(tmp_path)

    def reserve(i):
        try:
            return book.reserve("A", proposal(i), week="2026-W38")
        except BudgetError as exc:
            return str(exc)

    with ThreadPoolExecutor(max_workers=8) as pool:
        outcomes = list(pool.map(reserve, range(8)))
    assert sum(isinstance(x, dict) for x in outcomes) == 2
    assert book.report()["reserved_slots"] == 2


def test_timeout_and_failed_submission_never_release_or_double_charge_slot(tmp_path):
    book = installed(tmp_path)
    item = book.reserve("A", proposal(1), week="2026-W38")
    book.note_submission(
        item["attempt_id"], outcome="unknown", response={"error": "timeout"}
    )
    assert (
        book.reserve("A", proposal(1), week="2026-W38")["attempt_id"]
        == item["attempt_id"]
    )
    assert book.report()["reserved_slots"] == 1
    assert book.report()["unknown_submissions"] == 1
    book.note_submission(
        item["attempt_id"], outcome="rejected", response={"error": "schema"}
    )
    assert book.report()["reserved_slots"] == 1
    assert book.report()["recorded_validation_jobs"] == 0
    assert book.report()["unknown_submissions"] == 1
    assert book.report()["attempts"][0]["submission"] == "unknown"


def test_refused_retry_cannot_rewrite_the_first_uncertain_dispatch(tmp_path):
    book = installed(tmp_path)
    item = book.reserve("A", proposal(1), week="2026-W38")
    book.note_submission(
        item["attempt_id"], outcome="unknown", response={"error": "timeout"}
    )
    book.note_submission(
        item["attempt_id"], outcome="unknown", response={"error": "timeout"}
    )
    book.note_submission(
        item["attempt_id"],
        outcome="rejected",
        response={"error": "intake_schema_invalid"},
    )
    report = book.report()
    assert report["unknown_submissions"] == 1
    assert report["submitted_jobs"] == 0 and report["preexisting_jobs_returned"] == 0
    assert report["attempts"][0]["submission"] == "unknown"
    # The refusals stay visible as events even though they are not the state.
    assert [e["outcome"] for e in report["attempts"][0]["events"]] == [
        "unknown",
        "unknown",
        "rejected",
    ]


def test_later_acceptance_resolves_an_unknown_dispatch_and_keeps_its_trace(tmp_path):
    book = installed(tmp_path)
    item = book.reserve("A", proposal(1), week="2026-W38")
    book.note_submission(
        item["attempt_id"], outcome="unknown", response={"error": "timeout"}
    )
    unknown_at = book.report()["attempts"][0]["events"][0]["at"]
    book.note_submission(
        item["attempt_id"],
        outcome="submitted",
        response={
            "proposal_id": "item-1",
            "job_id": JOB_ID,
            "payload_sha256": "c" * 64,
            "duplicate": True,
        },
    )
    report = book.report()
    assert report["unknown_submissions"] == 0
    assert report["submitted_jobs"] == 1
    assert report["resolved_unknown_submissions"] == 1
    assert [
        (row["attempt_id"], row["direction"])
        for row in report["resolved_unknown_attempts"]
    ] == [(item["attempt_id"], "A")]
    resolution = report["attempts"][0]["resolution"]
    assert resolution["from"] == "unknown" and resolution["to"] == "submitted"
    assert resolution["prior_unknown_at"] == unknown_at
    assert [e["outcome"] for e in report["attempts"][0]["events"]] == [
        "unknown",
        "submitted",
    ]
    # Only an unsettled earlier dispatch explains a job the platform already had.
    assert report["preexisting_jobs_returned"] == 1


def test_a_settled_refusal_is_not_reopened_by_a_later_acceptance(tmp_path):
    book = installed(tmp_path)
    item = book.reserve("A", proposal(1), week="2026-W38")
    book.note_submission(
        item["attempt_id"],
        outcome="rejected",
        response={"error": "intake_schema_invalid"},
    )
    for outcome, response in (
        (
            "submitted",
            {
                "proposal_id": "item-1",
                "job_id": JOB_ID,
                "payload_sha256": "c" * 64,
            },
        ),
        ("unknown", {"error": "timeout"}),
    ):
        with pytest.raises(BudgetError, match="submission_outcome_monotonic_violation"):
            book.note_submission(item["attempt_id"], outcome=outcome, response=response)
    report = book.report()
    assert report["attempts"][0]["submission"] == "rejected"
    assert report["unknown_submissions"] == 0 and report["submitted_jobs"] == 0


def test_a_recorded_job_is_never_reclassified_as_preexisting(tmp_path):
    book = installed(tmp_path)
    item = book.reserve("A", proposal(1), week="2026-W38")
    accept = {"proposal_id": "item-1", "job_id": JOB_ID, "payload_sha256": "c" * 64}
    book.note_submission(
        item["attempt_id"], outcome="submitted", response={**accept, "duplicate": False}
    )
    assert book.report()["preexisting_jobs_returned"] == 0
    book.note_submission(
        item["attempt_id"], outcome="submitted", response={**accept, "duplicate": True}
    )
    report = book.report()
    assert report["submitted_jobs"] == 1
    assert report["preexisting_jobs_returned"] == 0
    assert report["attempts"][0]["duplicate_submission"] is False


def test_racing_coordinators_cannot_report_a_self_created_job_as_preexisting(tmp_path):
    book = installed(tmp_path)
    item = book.reserve("A", proposal(1), week="2026-W38")
    accept = {"proposal_id": "item-1", "job_id": JOB_ID, "payload_sha256": "c" * 64}

    def submit(duplicate):
        book.note_submission(
            item["attempt_id"],
            outcome="submitted",
            response={**accept, "duplicate": duplicate},
        )

    # Two coordinators submit the same proposal; the platform answers both that
    # the job already existed. Neither row was dispatched before, so the job is
    # this ledger's own and cannot be counted as preexisting.
    with ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(submit, [True, True]))
    report = book.report()
    assert report["submitted_jobs"] == 1
    assert report["preexisting_jobs_returned"] == 0
    assert report["attempts"][0]["duplicate_submission"] is False


def test_report_counts_proposals_not_the_validations_they_can_spend(tmp_path):
    book = installed(tmp_path)
    book.reserve("A", proposal(1), week="2026-W38")
    book.reserve("A", proposal(2), week="2026-W38")
    report = book.report()
    assert report["reserved_proposals"] == 2 and report["reserved_slots"] == 2
    assert report["validations_per_proposal"] == 2
    assert report["worst_case_validations"] == 4
    assert report["remaining_slots"] == 0
    by_direction = {r["direction"]: r for r in report["directions"]}
    assert by_direction["A"]["reserved_slots"] == 2
    assert by_direction["A"]["worst_case_validations"] == 4
    assert all(
        attempt["validation_multiplier"] == 2 for attempt in report["attempts"]
    )


def test_bound_sync_counts_real_validation_not_queued_or_declared_success(tmp_path):
    book = installed(tmp_path)
    item = book.reserve("A", proposal(1), week="2026-W38")
    book.note_submission(
        item["attempt_id"],
        outcome="submitted",
        response={
            "job_id": JOB_ID,
            "proposal_id": "item-1",
            "payload_sha256": item["payload_digest"],
        },
    )
    with pytest.raises(BudgetError, match="sync_payload_mismatch"):
        book.note_verified_sync(
            item["attempt_id"],
            {"job_id": JOB_ID, "proposal_id": "item-1", "payload_sha256": "0" * 64},
        )
    queued = {
        "job_id": JOB_ID,
        "proposal_id": "item-1",
        "updated_at": "2026-09-20T09:00:00+00:00",
        "payload_sha256": item["payload_digest"],
        "status": "queued",
        "results": [],
    }
    book.note_verified_sync(item["attempt_id"], queued)
    assert book.report()["recorded_validation_jobs"] == 0
    done = {
        **queued,
        "updated_at": "2026-09-20T10:00:00+00:00",
        "status": "failed",
        "outcome": "quality_rejected",
        "results": [{"validation_sha256": "f" * 64, "validation_id": "validation-one"}],
    }
    book.note_verified_sync(item["attempt_id"], done)
    report = book.report()
    assert report["recorded_validation_jobs"] == 1
    assert report["terminal_jobs"] == 1 and report["reserved_slots"] == 1
    assert report["attempts"][0]["job_status"] == "failed"
    assert report["attempts"][0]["outcome"] == "quality_rejected"


def test_other_week_duplicate_initialization_and_digest_change_rejected(tmp_path):
    book = installed(tmp_path)
    with pytest.raises(BudgetError, match="week_mismatch"):
        book.reserve("A", proposal(1), week="2026-W39")
    with pytest.raises(BudgetError, match="already_initialized"):
        book.initialize_verified_plan(plan(), verifier_receipt={})
    data = book.root / "state.json"
    text = data.read_text().replace('"backtest_budget": 2', '"backtest_budget": 200')
    data.write_text(text)
    with pytest.raises(BudgetError, match="plan_digest_mismatch"):
        book.reserve("A", proposal(1), week="2026-W38")


def test_failed_plan_is_not_a_usable_compute_quota(tmp_path):
    value = plan()
    value["compute_allocation_validated"] = False
    value["plan_digest"] = digest(
        {k: v for k, v in value.items() if k != "plan_digest"}
    )
    with pytest.raises(BudgetError, match="verified_compute_plan_required"):
        ComputeBudget(tmp_path / "bad").initialize_verified_plan(
            value, verifier_receipt={}
        )
    assert not (tmp_path / "bad").exists()


def test_cli_init_runs_fixed_verifier_and_cannot_import_a_passed_plan(
    tmp_path, monkeypatch, capsys
):
    from hqa import research_compute_budget_cli as cli

    calls = []

    def verify(bundle, **kwargs):
        calls.append((bundle, kwargs))
        return {"weekly-plan.json": plan(), "local-evidence.json": {"source": "sealed"}}

    monkeypatch.setattr(cli, "plan_verified_public_pilot", verify)
    budget = tmp_path / "budget.json"
    budget.write_text("{}")
    assert (
        cli.main(
            [
                "--store",
                str(tmp_path / "quota"),
                "init",
                "--bundle",
                str(tmp_path / "bundle"),
                "--expect-manifest",
                "a" * 64,
                "--budget",
                str(budget),
            ]
        )
        == 0
    )
    assert len(calls) == 1
    assert json.loads(capsys.readouterr().out)["report"]["reserved_slots"] == 0


def test_cli_retry_after_timeout_uses_same_slot_and_show_is_read_only(
    tmp_path, monkeypatch, capsys
):
    from hqa import research_compute_budget_cli as cli

    value = plan()
    value["week"] = datetime.now(ZoneInfo("Asia/Shanghai")).strftime("%G-W%V")
    value["plan_digest"] = digest(
        {k: v for k, v in value.items() if k != "plan_digest"}
    )
    book = ComputeBudget(tmp_path / "quota")
    book.initialize_verified_plan(value, verifier_receipt={})
    source = tmp_path / "proposal.json"
    source.write_text(json.dumps(proposal(1)))
    calls = []

    def invoke(action, **kwargs):
        calls.append(action)
        if len(calls) == 1:
            raise BudgetError("intake_submission_outcome_unknown")
        return {
            "job_id": JOB_ID,
            "proposal_id": "item-1",
            "updated_at": "2026-09-20T09:00:00+00:00",
            "payload_sha256": "c" * 64,
            "status": "queued",
            "results": [],
        }

    monkeypatch.setattr(cli, "_intake", invoke)
    args = [
        "--store",
        str(book.root),
        "submit",
        "--direction",
        "A",
        "--proposal",
        str(source),
    ]
    assert cli.main(args) == 2
    assert book.report()["reserved_slots"] == 1
    assert cli.main(args) == 0
    assert cli.main(args) == 0  # Known job must not be submitted again.
    assert calls == ["submit", "submit"]
    assert cli.main(["--store", str(book.root), "sync"]) == 0
    assert calls == ["submit", "submit", "show"]
    assert book.report()["remaining_slots"] == 1
    assert book.report()["recorded_validation_jobs"] == 0


def test_failed_show_keeps_last_known_fact_and_returns_nonzero(
    tmp_path, monkeypatch, capsys
):
    from hqa import research_compute_budget_cli as cli

    book = installed(tmp_path)
    item = book.reserve("A", proposal(1), week="2026-W38")
    book.note_submission(
        item["attempt_id"],
        outcome="submitted",
        response={
            "job_id": JOB_ID,
            "proposal_id": "item-1",
            "payload_sha256": "c" * 64,
        },
    )
    old = (book.root / "state.json").read_bytes()

    def failed(*args, **kwargs):
        raise BudgetError("transport_failed")

    monkeypatch.setattr(cli, "_intake", failed)
    assert cli.main(["--store", str(book.root), "sync"]) == 2
    assert (book.root / "state.json").read_bytes() == old
    assert json.loads(capsys.readouterr().out)["ok"] is False


def test_cli_never_resends_a_refused_dispatch(tmp_path, monkeypatch, capsys):
    from hqa import research_compute_budget_cli as cli

    value = plan()
    value["week"] = datetime.now(ZoneInfo("Asia/Shanghai")).strftime("%G-W%V")
    value["plan_digest"] = digest(
        {k: v for k, v in value.items() if k != "plan_digest"}
    )
    book = ComputeBudget(tmp_path / "quota")
    book.initialize_verified_plan(value, verifier_receipt={})
    source = tmp_path / "proposal.json"
    source.write_text(json.dumps(proposal(1)))
    calls = []

    def refuse(action, **kwargs):
        calls.append(action)
        return {"status": "error", "error": "intake_schema_invalid"}

    monkeypatch.setattr(cli, "_intake", refuse)
    args = [
        "--store",
        str(book.root),
        "submit",
        "--direction",
        "A",
        "--proposal",
        str(source),
    ]
    assert cli.main(args) == 2
    assert book.report()["attempts"][0]["submission"] == "rejected"
    assert json.loads(capsys.readouterr().out)["error"] == "intake_rejected"
    assert cli.main(args) == 2
    assert calls == ["submit"]
    guard = json.loads(capsys.readouterr().out)
    assert guard["ok"] is False and guard["error"] == "intake_already_rejected"
    assert guard["report"]["unknown_submissions"] == 0


def test_accepted_job_identity_and_existing_record_cannot_be_replaced(tmp_path):
    book = installed(tmp_path)
    item = book.reserve("A", proposal(1), week="2026-W38")
    book.note_submission(
        item["attempt_id"],
        outcome="submitted",
        response={
            "job_id": JOB_ID,
            "proposal_id": "item-1",
            "payload_sha256": "c" * 64,
        },
    )
    with pytest.raises(BudgetError, match="identity_changed"):
        book.note_submission(
            item["attempt_id"],
            outcome="submitted",
            response={
                "job_id": JOB_ID,
                "proposal_id": "item-1",
                "payload_sha256": "d" * 64,
            },
        )
    with pytest.raises(BudgetError, match="cannot_be_erased"):
        book.note_submission(
            item["attempt_id"], outcome="rejected", response={"error": "changed"}
        )
    with pytest.raises(BudgetError, match="direction_changed"):
        book.reserve("B", proposal(1), week="2026-W38")


def test_intake_sync_event_binds_digest_and_its_scope(tmp_path):
    book = installed(tmp_path)
    item = book.reserve("A", proposal(1), week="2026-W38")
    book.note_submission(
        item["attempt_id"],
        outcome="submitted",
        response={"proposal_id": "item-1", "job_id": JOB_ID, "payload_sha256": "c" * 64},
    )
    job = {
        "proposal_id": "item-1",
        "job_id": JOB_ID,
        "payload_sha256": "c" * 64,
        "updated_at": "2026-09-20T10:00:00+00:00",
        "status": "completed",
        "results": [{"validation_sha256": "f" * 64}],
    }
    book.note_verified_sync(item["attempt_id"], job)
    event = book.report()["attempts"][0]["events"][-1]
    assert event["kind"] == "intake_sync"
    assert event["record_digest"] == digest(job)
    assert event["digest_scope"] == "full_record"
    projected = {
        **job,
        "projection": "compact_intake_job/v1",
        "updated_at": "2026-09-20T11:00:00+00:00",
    }
    book.note_verified_sync(item["attempt_id"], projected)
    event = book.report()["attempts"][0]["events"][-1]
    assert event["record_digest"] == digest(projected)
    assert event["digest_scope"] == "compact_intake_job/v1"
