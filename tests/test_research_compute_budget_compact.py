"""Transport-only fixtures; never submit a research job or manufacture qualification."""

import json
from types import SimpleNamespace

import pytest

from hqa import research_compute_budget_cli as cli
from hqa.research_compute_budget import BudgetError


@pytest.fixture
def wrapper(tmp_path, monkeypatch):
    monkeypatch.setattr(cli.Path, "home", lambda: tmp_path)
    path = tmp_path / ".hermes/scripts/hqa-research-intake.sh"
    path.parent.mkdir(parents=True)
    path.write_text("# transport fixture; never executed\n")
    return path


def test_show_requests_compact_and_preserves_bound_or_unknown_receipts(
    wrapper, monkeypatch
):
    document = {
        "contract": "hqa.external_research_intake/v1",
        "action": "show",
        "projection": "compact_intake_job/v1",
        "job_id": "intake-" + "a" * 24,
        "status": "failed",
        "outcome": "quality_rejected",
        "results": [
            {
                "validation_sha256": "b" * 64,
                "diagnostics": {
                    "status": "available",
                    "binding": "archived_validation_sha256_not_revalidation",
                },
            },
            {"validation_sha256": "c" * 64, "diagnostics": {"status": "unavailable"}},
        ],
    }
    calls = []

    def run(args, **kwargs):
        calls.append((args, kwargs))
        return SimpleNamespace(stdout=json.dumps(document), returncode=1)

    monkeypatch.setattr(cli.subprocess, "run", run)
    assert cli._intake("show", job_id=document["job_id"]) == document
    assert calls[0][0] == [
        "bash",
        str(wrapper),
        "show",
        document["job_id"],
        "--compact",
    ]
    assert calls[0][1]["timeout"] == 180


def test_show_requires_explicit_compact_projection(wrapper, monkeypatch):
    document = {
        "contract": "hqa.external_research_intake/v1",
        "action": "show",
        "status": "completed",
    }
    monkeypatch.setattr(
        cli.subprocess,
        "run",
        lambda *a, **k: SimpleNamespace(stdout=json.dumps(document), returncode=0),
    )
    with pytest.raises(BudgetError, match="intake_response_unbound"):
        cli._intake("show", job_id="intake-" + "a" * 24)


def test_compact_still_enforces_original_two_mib_limit(wrapper, monkeypatch):
    document = {
        "contract": "hqa.external_research_intake/v1",
        "action": "show",
        "projection": "compact_intake_job/v1",
        "extra": "x" * (2 * 1024 * 1024),
    }
    monkeypatch.setattr(
        cli.subprocess,
        "run",
        lambda *a, **k: SimpleNamespace(stdout=json.dumps(document), returncode=0),
    )
    with pytest.raises(BudgetError, match="intake_response_too_large"):
        cli._intake("show", job_id="intake-" + "a" * 24)
