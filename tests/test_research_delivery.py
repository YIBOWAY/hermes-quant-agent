from __future__ import annotations

import copy
import hashlib
import json
import stat
import zipfile
from types import SimpleNamespace

import pytest
from hqa.research_delivery import (
    PUBLIC_PILOT_METHODS,
    ArchiveLimits,
    DeliveryError,
    attempts_from_delivery,
    build_attempt_manifest,
    digest,
    freeze_research_budget,
    inspect_delivery_zip,
    local_evidence_digest_body,
    plan_verified_public_pilot,
    plan_weekly_convergence,
    reconcile_snapshots,
    validate_hypothesis_card,
    write_new_bundle,
    write_public_pilot_week,
)
from hqa.research_delivery_cli import main


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def card():
    return dict(
        mechanism="lagged prices",
        who_loses="reversal traders",
        falsifiable_prediction="positive rank IC",
        required_fields=["close"],
        test_protocol="fixed window and direction",
        prior_evidence="original study",
        expressibility="local_dsl",
        data_need_ids=[],
        adaptation_diff="none",
    )


def local_sync():
    result = {
        "policy": {"enabled": True},
        "items": [
            {
                "job_id": "job-1",
                "proposal_id": "p1",
                "status": "failed",
                "outcome": "quality_rejected",
                "evaluation_id": None,
                "record_sha256": "a" * 64,
            }
        ],
    }
    return {**result, "content_sha256": digest(result)}


def package(tmp_path, *, edit=None, extra=None, compression=zipfile.ZIP_STORED):
    markdown = """# X
| expressibility | `cloud_osap_public` |
| data_need_ids | `SIGNALS`, `RETURNS` |
## mechanism
price continuation
## who_loses
recent losers
## falsifiable_prediction
positive IC
## required_fields
permno, yyyymm, close
## test_protocol
fixed before running
## prior_evidence
source paper
## adaptation_diff
missing stock data
"""
    local = local_sync()
    cloud = {
        "sync_report": {"content_sha256": local["content_sha256"]},
        "mac_jobs": [
            {k: v for k, v in local["items"][0].items() if k != "record_sha256"}
        ],
    }
    contents = {
        "cards/X.md": markdown.encode(),
        "meta/freeze_config.json": json.dumps(
            {
                "features": [{"name": "X", "sign": 1}],
                "frequency": "monthly",
                "window_target": "2016..2024",
            }
        ).encode(),
        "meta/coverage.json": b'{"stock_panel_available":false,"stock_returns_available":false}',
        "meta/retrieval.json": b'{"retrieved_at_utc8":"2026-09-20 16:51:52 +0800"}',
        "results/stock_rankic_quintiles.csv": b"status,reason\nNOT_COMPUTED,no data\n",
        "attempts_failures.csv": (
            b"step,detail,ok,reason,ts_utc8\n"
            b"download,panel,False,quota,t1\n"
            b"summary,ports,True,only portfolios,t2\n"
        ),
        "reconciliation/sync_report_raw.txt": json.dumps(local).encode(),
        "reconciliation/cloud-local-reconciliation.json": json.dumps(cloud).encode(),
        "scripts/untrusted.py": (
            f"from pathlib import Path\nPath({str(tmp_path / 'executed')!r}).write_text('bad')"
        ).encode(),
    }
    manifest = {
        "created_at_utc8": "2026-09-20 08:53:52 +0800",
        "stock_panel_rows": 0,
        "files": [
            {"path": k, "sha256": sha(v), "bytes": len(v)} for k, v in contents.items()
        ],
    }
    contents["meta/manifest.json"] = json.dumps(manifest).encode()
    contents["meta/manifest.sha256"] = sha(contents["meta/manifest.json"]).encode()
    if edit:
        edit(contents)
    path = tmp_path / "package.zip"
    with zipfile.ZipFile(path, "w", compression=compression) as z:
        for name, raw in contents.items():
            z.writestr("bundle/" + name, raw)
        if extra:
            extra(z)
    return path


def valid_delivery():
    cards = {name: validate_hypothesis_card(card()) for name in ["A", "B", "C"]}
    d = {
        "cards": cards,
        "definition_digests": {name: digest(name) for name in cards},
        "archive_sha256": "b" * 64,
        "data_status": "requires_local_validation",
        "raw_attempts": [],
        "scope": "test package only",
        "reconciliation": {"status": "matched"},
    }
    return {**d, "delivery_digest": digest(d)}


def test_verified_public_plan_uses_fixed_platform_command_and_observed_results(
    tmp_path, monkeypatch
):
    from hqa import config

    platform = tmp_path / "platform"
    module = platform / "src/quant_system/research/public_pilot_evidence.py"
    module.parent.mkdir(parents=True)
    module.write_text("# trusted local verifier fixture")
    python = platform / ".venv/bin/python"
    python.parent.mkdir(parents=True)
    python.write_text("fixture")
    monkeypatch.setattr(config, "AIQP_DIR", platform)
    methods = []
    for name, ic, spread in [
        ("Mom12m", -0.01, -0.002),
        ("STreversal", 0.02, 0.005),
        ("generic_monthly_realized_volatility", 0.001, -0.007),
    ]:
        methods.append(
            {
                "factor": name,
                "status": "verified",
                "completed_attempts": 1,
                "definition_digest": digest(name),
                "input_digest": "b" * 64,
                "rank_ic": {
                    "mean": ic,
                    "observed_months": 108,
                    "newey_west": {"t_stat": 1.0, "reason": None},
                },
                "q5_q1": {
                    "mean": spread,
                    "observed_months": 80,
                    "newey_west": {"t_stat": 1.0, "reason": None},
                },
                "coverage": {"paired_fraction": 0.93},
            }
        )
    receipt = {
        "schema_version": "qs.public_pilot_local_evidence/v1",
        "status": "verified",
        "supported_scope": "public_price_pilot/v1_fixed_three_methods",
        "methods": methods,
        "bundle_manifest_sha256": "a" * 64,
        "input_manifest_sha256": "b" * 64,
        "trusted_sources": {"verifier_sha256": sha(module.read_bytes())},
        "local_trusted_functions_executed": True,
        "source_code_executed": False,
        "capital_authority": False,
        "admission_authority": False,
        "jobs_submitted": 0,
    }
    receipt["evidence_digest"] = digest(receipt)
    calls = []

    def run(command, **kwargs):
        calls.append((command, kwargs))
        return SimpleNamespace(returncode=0, stdout=json.dumps(receipt), stderr="")

    monkeypatch.setattr("hqa.research_delivery.subprocess.run", run)
    budget = freeze_research_budget(
        {
            "Mom12m": 0,
            "STreversal": 2,
            "generic_monthly_realized_volatility": 0,
        },
        total_backtests=2,
        week="2026-W38",
    )
    result = plan_verified_public_pilot(
        tmp_path / "bundle", expected_manifest_sha256="a" * 64, budget=budget
    )
    plan = result["weekly-plan.json"]
    assert [
        (r["direction"], r["action"], r["backtest_budget"]) for r in plan["decisions"]
    ] == [
        ("Mom12m", "archive", 0),
        ("STreversal", "continue", 2),
        ("generic_monthly_realized_volatility", "archive", 0),
    ]
    assert plan["allocated_backtests"] == 2 and plan["unspent_backtests"] == 0
    assert plan["compute_allocation_validated"] is True
    assert plan["execution_authorized"] is False and plan["jobs_submitted"] == 0
    assert calls[0][0][:3] == [
        str(python),
        "-m",
        "quant_system.research.public_pilot_evidence",
    ]
    assert calls[0][1]["env"]["PYTHONPATH"] == str(platform / "src")
    assert result["all-attempts.json"]["total"] == 3
    relocated = plan_verified_public_pilot(
        tmp_path / "relocated-bundle", expected_manifest_sha256="a" * 64, budget=budget
    )
    assert [r["attempt_id"] for r in result["all-attempts.json"]["attempts"]] == [
        r["attempt_id"] for r in relocated["all-attempts.json"]["attempts"]
    ]
    with pytest.raises(DeliveryError, match="duplicate_or_unbound_attempt_id"):
        build_attempt_manifest(
            result["all-attempts.json"]["attempts"]
            + relocated["all-attempts.json"]["attempts"],
            source_scope="relocation_not_new_research",
        )
    receipt["bundle_manifest_sha256"] = "c" * 64
    receipt["evidence_digest"] = digest(
        {k: v for k, v in receipt.items() if k != "evidence_digest"}
    )
    repackaged = plan_verified_public_pilot(
        tmp_path / "repackaged", expected_manifest_sha256="c" * 64, budget=budget
    )
    assert [r["attempt_id"] for r in result["all-attempts.json"]["attempts"]] == [
        r["attempt_id"] for r in repackaged["all-attempts.json"]["attempts"]
    ]
    written = write_public_pilot_week(tmp_path / "published", result)
    assert "weekly-plan.csv" in written["files"]
    assert len((tmp_path / "published/weekly-plan.csv").read_text().splitlines()) == 4
    receipt["trusted_sources"]["verifier_sha256"] = "0" * 64
    receipt["bundle_manifest_sha256"] = "a" * 64
    receipt["evidence_digest"] = digest(
        {k: v for k, v in receipt.items() if k != "evidence_digest"}
    )
    with pytest.raises(DeliveryError, match="unbound_local_verifier_receipt"):
        plan_verified_public_pilot(
            tmp_path / "bundle", expected_manifest_sha256="a" * 64, budget=budget
        )


def pilot_platform(tmp_path, monkeypatch, series):
    """Install the fixed verifier fixture and return its signed receipt."""
    from hqa import config

    platform = tmp_path / "platform"
    module = platform / "src/quant_system/research/public_pilot_evidence.py"
    module.parent.mkdir(parents=True, exist_ok=True)
    module.write_text("# trusted local verifier fixture")
    python = platform / ".venv/bin/python"
    python.parent.mkdir(parents=True, exist_ok=True)
    python.write_text("fixture")
    monkeypatch.setattr(config, "AIQP_DIR", platform)
    methods = []
    for name, ic, spread in series:
        methods.append(
            {
                "factor": name,
                "status": "verified",
                "completed_attempts": 1,
                "definition_digest": digest(name),
                "input_digest": "b" * 64,
                "rank_ic": {
                    "mean": ic,
                    "observed_months": 108,
                    "newey_west": {"t_stat": 1.0, "reason": None},
                },
                "q5_q1": {
                    "mean": spread,
                    "observed_months": 80,
                    "newey_west": {"t_stat": 1.0, "reason": None},
                },
                "coverage": {"paired_fraction": 0.93},
            }
        )
    receipt = {
        "schema_version": "qs.public_pilot_local_evidence/v1",
        "status": "verified",
        "supported_scope": "public_price_pilot/v1_fixed_three_methods",
        "methods": methods,
        "bundle_manifest_sha256": "a" * 64,
        "input_manifest_sha256": "b" * 64,
        "trusted_sources": {"verifier_sha256": sha(module.read_bytes())},
        "local_trusted_functions_executed": True,
        "source_code_executed": False,
        "capital_authority": False,
        "admission_authority": False,
        "jobs_submitted": 0,
    }
    receipt["evidence_digest"] = digest(receipt)
    monkeypatch.setattr(
        "hqa.research_delivery.subprocess.run",
        lambda command, **kwargs: SimpleNamespace(
            returncode=0, stdout=json.dumps(receipt), stderr=""
        ),
    )
    return module, platform


ONE_CONTINUE = [("Mom12m", -0.01, -0.002), ("STreversal", 0.02, 0.005)]
NONE_CONTINUE = [("Mom12m", -0.01, -0.002), ("STreversal", -0.02, -0.005)]


def test_public_pilot_quota_is_bound_to_the_verified_actions(tmp_path, monkeypatch):
    pilot_platform(
        tmp_path,
        monkeypatch,
        [*ONE_CONTINUE, ("generic_monthly_realized_volatility", 0.001, -0.007)],
    )
    default = freeze_research_budget(
        {"Mom12m": 0, "STreversal": 2, "generic_monthly_realized_volatility": 0},
        total_backtests=2,
        week="2026-W38",
    )
    plan = plan_verified_public_pilot(
        tmp_path / "bundle", expected_manifest_sha256="a" * 64, budget=default
    )["weekly-plan.json"]
    assert plan["compute_allocation_validated"] is True
    assert plan["allocated_backtests"] == 2 and plan["unspent_backtests"] == 0
    inflated = freeze_research_budget(
        {name: 100 for name in PUBLIC_PILOT_METHODS},
        total_backtests=100,
        week="2026-W38",
    )
    with pytest.raises(DeliveryError, match="public_pilot_budget_not_evidence_bound"):
        plan_verified_public_pilot(
            tmp_path / "bundle", expected_manifest_sha256="a" * 64, budget=inflated
        )


def test_public_pilot_quota_follows_the_measured_actions(tmp_path, monkeypatch):
    pilot_platform(
        tmp_path,
        monkeypatch,
        [*NONE_CONTINUE, ("generic_monthly_realized_volatility", 0.001, -0.007)],
    )
    plan = plan_verified_public_pilot(
        tmp_path / "bundle",
        expected_manifest_sha256="a" * 64,
        budget=freeze_research_budget(
            {name: 0 for name in PUBLIC_PILOT_METHODS},
            total_backtests=0,
            week="2026-W38",
        ),
    )["weekly-plan.json"]
    assert [r["action"] for r in plan["decisions"]] == ["archive"] * 3
    assert plan["allocated_backtests"] == 0
    with pytest.raises(DeliveryError, match="public_pilot_budget_not_evidence_bound"):
        plan_verified_public_pilot(
            tmp_path / "bundle",
            expected_manifest_sha256="a" * 64,
            budget=freeze_research_budget(
                {
                    "Mom12m": 0,
                    "STreversal": 2,
                    "generic_monthly_realized_volatility": 0,
                },
                total_backtests=2,
                week="2026-W38",
            ),
        )


def test_local_evidence_digest_rule_matches_the_published_document(
    tmp_path, monkeypatch
):
    module, platform = pilot_platform(
        tmp_path,
        monkeypatch,
        [*ONE_CONTINUE, ("generic_monthly_realized_volatility", 0.001, -0.007)],
    )
    result = plan_verified_public_pilot(
        tmp_path / "bundle",
        expected_manifest_sha256="a" * 64,
        budget=freeze_research_budget(
            {"Mom12m": 0, "STreversal": 2, "generic_monthly_realized_volatility": 0},
            total_backtests=2,
            week="2026-W38",
        ),
    )
    published = result["local-evidence.json"]
    assert published["transport"]["verifier_sha256"] == sha(module.read_bytes())
    assert published["transport"]["configured_platform_root"] == str(platform)
    body = local_evidence_digest_body(published)
    assert "transport" not in body and "evidence_digest" not in body
    assert digest(body) == published["evidence_digest"]
    historical = {k: v for k, v in published.items() if k != "transport"}
    assert (
        digest(local_evidence_digest_body(historical)) == historical["evidence_digest"]
    )
    tampered = {**published, "bundle_manifest_sha256": "f" * 64}
    assert digest(local_evidence_digest_body(tampered)) != tampered["evidence_digest"]
    write_public_pilot_week(tmp_path / "published", result)
    on_disk = json.loads((tmp_path / "published/local-evidence.json").read_text())
    assert digest(local_evidence_digest_body(on_disk)) == on_disk["evidence_digest"]


def test_verified_public_cli_does_not_accept_arbitrary_local_evidence(tmp_path):
    with pytest.raises(SystemExit) as error:
        main(
            [
                "weekly-public-pilot",
                "--bundle",
                str(tmp_path),
                "--expect-sha",
                "a" * 64,
                "--budget",
                "budget.json",
                "--output",
                str(tmp_path / "output"),
                "--local-evidence",
                "self-signed.json",
            ]
        )
    assert error.value.code == 2


def test_all_nine_card_fields_required():
    assert len(validate_hypothesis_card(card())["hypothesis_digest"]) == 64
    for name in card():
        broken = card()
        del broken[name]
        with pytest.raises(DeliveryError, match="fields_missing"):
            validate_hypothesis_card(broken)


def test_duplicate_required_fields_rejected():
    c = card()
    c["required_fields"] = ["close", "close"]
    with pytest.raises(DeliveryError):
        validate_hypothesis_card(c)


def test_zip_integrity_and_empty_data_never_executes_code(tmp_path):
    path = package(tmp_path)
    before = path.read_bytes()
    report = inspect_delivery_zip(path, expected_sha256=sha(before))
    assert (
        report["integrity_status"] == "verified"
        and report["data_status"] == "not_computed"
    )
    assert report["parquet_rows_independently_decoded"] is False
    assert report["warnings"] == ["sealed_timestamp_precedes_retrieval"]
    assert not (tmp_path / "executed").exists() and path.read_bytes() == before
    assert report["reconciliation"]["differences"] == [
        {"kind": "record_digest_missing", "job_id": "job-1"}
    ]


@pytest.mark.parametrize(
    "name",
    ["../escape", "/absolute", "bundle/../escape", "C:/escape", "bundle\\escape"],
)
def test_zip_path_traversal_rejected(tmp_path, name):
    path = package(tmp_path, extra=lambda z: z.writestr(name, b"x"))
    with pytest.raises(DeliveryError, match="unsafe_archive_path"):
        inspect_delivery_zip(path)


def test_duplicate_zip_name_rejected(tmp_path):
    with pytest.warns(UserWarning):
        path = package(tmp_path, extra=lambda z: z.writestr("bundle/cards/X.md", b"x"))
    with pytest.raises(DeliveryError, match="duplicate_archive_name"):
        inspect_delivery_zip(path)


def test_symlink_rejected(tmp_path):
    def extra(z):
        item = zipfile.ZipInfo("bundle/link")
        item.create_system = 3
        item.external_attr = (stat.S_IFLNK | 0o777) << 16
        z.writestr(item, b"/etc/passwd")

    with pytest.raises(DeliveryError, match="symlink"):
        inspect_delivery_zip(package(tmp_path, extra=extra))


def test_compression_bomb_rejected_before_decode(tmp_path):
    path = package(
        tmp_path,
        extra=lambda z: z.writestr("bundle/bomb", b"a" * 1000000),
        compression=zipfile.ZIP_DEFLATED,
    )
    with pytest.raises(DeliveryError, match="entry_limit"):
        inspect_delivery_zip(path)


def test_size_and_entry_limits(tmp_path):
    path = package(tmp_path)
    with pytest.raises(DeliveryError, match="size_limit"):
        inspect_delivery_zip(path, limits=ArchiveLimits(archive_bytes=1))
    with pytest.raises(DeliveryError, match="expansion_limit"):
        inspect_delivery_zip(path, limits=ArchiveLimits(entries=1))


def test_tampered_and_unlisted_files_rejected(tmp_path):
    path = package(tmp_path, edit=lambda c: c.__setitem__("cards/X.md", b"tampered"))
    with pytest.raises(DeliveryError, match="digest_mismatch"):
        inspect_delivery_zip(path)
    path = package(tmp_path, extra=lambda z: z.writestr("bundle/unlisted", b"x"))
    with pytest.raises(DeliveryError, match="unlisted_archive_entry"):
        inspect_delivery_zip(path)


def test_duplicate_manifest_keys_rejected(tmp_path):
    path = package(
        tmp_path,
        edit=lambda c: c.__setitem__("meta/manifest.json", b'{"files":[],"files":[]}'),
    )
    with pytest.raises(DeliveryError, match="duplicate_json_key"):
        inspect_delivery_zip(path)


def test_sync_requires_content_and_record_digest_not_status_words():
    local = local_sync()
    ack = copy.deepcopy(local)
    assert reconcile_snapshots(local, ack)["status"] == "matched"
    ack = {
        "mac_jobs": [dict(local["items"][0], record_sha256="c" * 64)],
        "sync_report": {"content_sha256": local["content_sha256"]},
    }
    assert reconcile_snapshots(local, ack)["differences"] == [
        {"kind": "record_digest_mismatch", "job_id": "job-1"}
    ]
    ack["sync_report"]["content_sha256"] = "d" * 64
    assert (
        reconcile_snapshots(local, ack)["differences"][0]["kind"]
        == "content_digest_mismatch"
    )


def test_local_digest_and_duplicate_ack_fail_closed():
    local = local_sync()
    bad = copy.deepcopy(local)
    bad["items"][0]["outcome"] = "completed"
    with pytest.raises(DeliveryError, match="content_digest"):
        reconcile_snapshots(bad, local)
    ack = {
        "mac_jobs": local["items"] * 2,
        "sync_report": {"content_sha256": local["content_sha256"]},
    }
    with pytest.raises(DeliveryError, match="duplicate"):
        reconcile_snapshots(local, ack)


def test_projected_update_time_cannot_disagree_with_bound_record():
    local = local_sync()
    local["items"][0]["updated_at"] = "2026-09-20T08:00:00Z"
    local["content_sha256"] = digest(
        {"policy": local["policy"], "items": local["items"]}
    )
    ack = {
        "mac_jobs": [dict(local["items"][0], updated_at="2026-01-01T00:00:00Z")],
        "sync_report": {"content_sha256": local["content_sha256"]},
    }
    assert reconcile_snapshots(local, ack)["differences"] == [
        {"kind": "field_mismatch", "job_id": "job-1", "field": "updated_at"}
    ]


def test_cli_can_freeze_budget_before_weekly_decisions(tmp_path, capsys):
    directions = tmp_path / "directions.json"
    directions.write_text('{"A":2,"B":1}')
    output = tmp_path / "frozen"
    assert (
        main(
            [
                "freeze-budget",
                "--directions",
                str(directions),
                "--max-backtests",
                "2",
                "--week",
                "2026-W38",
                "--output",
                str(output),
            ]
        )
        == 0
    )
    assert (
        json.loads(capsys.readouterr().out)["status"] == "frozen_research_compute_only"
    )
    budget = json.loads((output / "budget.json").read_text())
    assert budget["capital_authority"] is False and budget["total_backtests"] == 2


def test_all_attempts_preserve_failed_and_uncomputed(tmp_path):
    d = inspect_delivery_zip(package(tmp_path))
    a = attempts_from_delivery(d)
    assert a["total"] == 3 and a["counts"] == {
        "success": 1,
        "failed": 1,
        "not_evaluated": 1,
    }
    assert len({r["attempt_id"] for r in a["attempts"]}) == 3
    assert a["historical_complete"] is False
    with pytest.raises(DeliveryError, match="duplicate"):
        build_attempt_manifest(a["attempts"] * 2, source_scope="same")


def test_empty_stock_data_has_zero_backtest_budget_even_with_portfolio_success(
    tmp_path,
):
    d = inspect_delivery_zip(package(tmp_path))
    a = attempts_from_delivery(d)
    budget = freeze_research_budget({"X": 5}, total_backtests=5, week="2026-W38")
    plan = plan_weekly_convergence(d, a, budget)
    assert (
        plan["allocated_backtests"] == 0
        and plan["decisions"][0]["action"] == "data_build"
    )
    assert plan["decisions"][0]["reason"] == "stock_data_missing_no_empty_panel_retry"


def test_weekly_is_deterministic_research_only_and_identity_bound():
    d = valid_delivery()
    a = attempts_from_delivery(d)
    b = freeze_research_budget(
        {"A": 2, "B": 2, "C": 2}, total_backtests=2, week="2026-W38"
    )
    evidence = {}
    for name, status in [("A", "success"), ("B", "failed"), ("C", "not_evaluated")]:
        evidence[name] = {
            "hypothesis_digest": d["cards"][name]["hypothesis_digest"],
            "definition_digest": d["definition_digests"][name],
            "input_digest": d["archive_sha256"],
            "evidence_kind": "bounded_local_factor_validation",
            "status": status,
            "quality_score": 0.4,
            "completed_attempts": 3,
        }
    p = plan_weekly_convergence(d, a, b, local_evidence=evidence)
    assert p == plan_weekly_convergence(d, a, b, local_evidence=evidence)
    assert [
        (r["direction"], r["action"], r["backtest_budget"]) for r in p["decisions"]
    ] == [
        ("A", "needs_local_receipt_validation", 0),
        ("B", "needs_local_receipt_validation", 0),
        ("C", "data_build", 0),
    ]
    assert p["decisions"][0]["proposed_action"] == "continue"
    assert p["decisions"][0]["proposed_backtest_budget"] == 2
    assert p["decisions"][1]["proposed_action"] == "archive"
    assert p["allocated_backtests"] == 0 and p["execution_authorized"] is False
    assert p["authority"] == "advisory_compute_plan"
    assert p["evidence_scope"] == "identity_binding_only"
    assert p["capital_authority"] is False and p["jobs_submitted"] == 0
    evidence["A"]["input_digest"] = "e" * 64
    with pytest.raises(DeliveryError, match="identity_mismatch"):
        plan_weekly_convergence(d, a, b, local_evidence=evidence)


def test_budget_tamper_and_invalid_cash_like_values_rejected():
    d = valid_delivery()
    a = attempts_from_delivery(d)
    b = freeze_research_budget(
        {"A": 2, "B": 2, "C": 2}, total_backtests=2, week="2026-W38"
    )
    b["total_backtests"] = 9999
    with pytest.raises(DeliveryError, match="budget_digest"):
        plan_weekly_convergence(d, a, b)
    with pytest.raises(DeliveryError):
        freeze_research_budget({"A": True}, total_backtests=1, week="2026-W38")
    with pytest.raises(DeliveryError):
        freeze_research_budget({"A": 1}, total_backtests=1, week="2026-W99")


def test_same_bound_attempt_cannot_change_status_to_become_a_new_trial():
    row = {
        "hypothesis_digest": "a" * 64,
        "definition_digest": "b" * 64,
        "input_digest": "c" * 64,
        "source_ref": "original:row-1",
        "stage": "evaluation",
        "scope": "test",
        "status": "failed",
    }
    with pytest.raises(DeliveryError, match="duplicate"):
        build_attempt_manifest([row, dict(row, status="success")], source_scope="test")


def test_frozen_budget_cannot_gain_cash_authority_even_with_rehashed_content():
    d = valid_delivery()
    a = attempts_from_delivery(d)
    b = freeze_research_budget(
        {"A": 1, "B": 1, "C": 1}, total_backtests=1, week="2026-W38"
    )
    b["capital_authority"] = True
    b["budget_digest"] = digest({k: v for k, v in b.items() if k != "budget_digest"})
    with pytest.raises(DeliveryError, match="budget_contract"):
        plan_weekly_convergence(d, a, b)


def test_cli_writes_new_bound_bundle_and_does_not_overwrite(tmp_path, capsys):
    archive = package(tmp_path)
    out = tmp_path / "weekly"
    args = [
        "weekly",
        "--zip",
        str(archive),
        "--expect-sha",
        sha(archive.read_bytes()),
        "--week",
        "2026-W38",
        "--output",
        str(out),
    ]
    assert main(args) == 0
    receipt = json.loads(capsys.readouterr().out)
    assert receipt["canonical_writes"] is False
    assert set(receipt["files"]) == {
        "delivery.json",
        "all-attempts.json",
        "budget.json",
        "weekly-plan.json",
    }
    plan = json.loads((out / "weekly-plan.json").read_text())
    assert plan["allocated_backtests"] == 0
    before = {p.name: p.read_bytes() for p in out.iterdir()}
    assert main(args) == 2
    assert before == {p.name: p.read_bytes() for p in out.iterdir()}
    with pytest.raises(DeliveryError, match="canonical_data"):
        write_new_bundle(
            "/Users/sunyibo/programs/Hermes-quant-agent/data/do-not-create",
            {"x.json": {}},
        )
