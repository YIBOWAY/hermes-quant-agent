from pathlib import Path


REPO = Path(__file__).resolve().parent.parent


def test_retired_product_sources_are_absent() -> None:
    retired = (
        "hqa/factor_automation.py",
        "hqa/factor_automation_cli.py",
        "hqa/factor_automation_policy.py",
        "hqa/factor_repro.py",
        "hqa/factor_repro_cli.py",
        "hqa/paper_gate_cli.py",
        "hqa/paper_research_cli.py",
        "hqa/paper_intake.py",
        "hqa/paper_intake_cli.py",
        "hqa/research_task_cli.py",
        "hqa/research_workflow_saga.py",
        "hqa/release_evidence.py",
        "hqa/release_manifest.py",
        "hqa/hermes_read_bridge.py",
        "hqa/hermes_read_bridge_cli.py",
        "scripts/hermes_read_bridge_live_smoke.py",
        "hqa/research_workflows.py",
        "hqa/intent_workflow.py",
        "config/factor_automation_policy.v1.json",
        ".superpowers/sdd/wave2-sceneb-runbook.md",
        "docs/runbooks/full-automation-paper.md",
        "scripts/hermes/hqa-factor-automation.sh",
        "scripts/hermes/hqa-factor-repro.sh",
        "scripts/hermes/hqa-paper-gate-show.py",
        "scripts/hermes/hqa-paper-source-stage.py",
    )

    assert [relative for relative in retired if (REPO / relative).exists()] == []


def test_current_skill_does_not_advertise_retired_workflows() -> None:
    skill = (REPO / "skills/hermes/hqa-quant/SKILL.md").read_text(encoding="utf-8")
    retired_terms = (
        "prepare-intent",
        "start-plan",
        "open-gate1",
        "open-gate2",
        "open-gate3",
        "hqa-factor-automation",
        "hqa-factor-repro",
        "legacy Gate CLIs",
    )

    assert [term for term in retired_terms if term in skill] == []
