from __future__ import annotations

import subprocess

import pytest

from hqa import config, quant_cli


class _FakeProc:
    def __init__(self, returncode, stdout, stderr=""):
        self.returncode = returncode
        self.stdout = stdout
        self.stderr = stderr


def test_run_doctor_invokes_cli_with_cwd(monkeypatch):
    seen = {}

    def fake_run(argv, **kwargs):
        seen["argv"] = argv
        seen["kwargs"] = kwargs
        return _FakeProc(0, "safety.dry_run=true\n")

    monkeypatch.setattr(quant_cli.subprocess, "run", fake_run)
    code, out = quant_cli.run_doctor()
    assert code == 0
    assert "safety.dry_run=true" in out
    assert seen["argv"][0].endswith("quant-system")
    assert seen["argv"][1] == "doctor"
    assert seen["kwargs"]["cwd"] == str(config.AIQP_DIR)
    assert seen["kwargs"]["stderr"] is subprocess.STDOUT
    assert seen["kwargs"]["timeout"] == 300
    assert seen["argv"][-1] == "--json"


def test_run_paper_account_snapshot_keeps_json_stdout_clean(monkeypatch):
    seen = {}
    payload = '{"account_id":"default","account_exists":false,"account":null}\n'

    def fake_run(argv, **kwargs):
        seen["argv"] = argv
        seen["kwargs"] = kwargs
        return _FakeProc(
            0,
            payload,
            stderr="paper account reconciliation unavailable\ntraceback noise\n",
        )

    monkeypatch.setattr(quant_cli, "_backend_env_file", lambda: None)
    monkeypatch.setattr(quant_cli.subprocess, "run", fake_run)

    code, out = quant_cli.run_paper_account_snapshot()

    assert code == 0
    assert out == payload
    assert seen["argv"][1:] == [
        "paper",
        "account-show",
        "--account",
        "default",
        "--format",
        "json",
    ]
    assert seen["kwargs"]["stderr"] is subprocess.PIPE


def test_run_paper_account_snapshot_returns_stderr_when_cli_crashes_before_json(
    monkeypatch,
):
    def fake_run(_argv, **_kwargs):
        return _FakeProc(2, "", stderr="unexpected CLI failure\n")

    monkeypatch.setattr(quant_cli.subprocess, "run", fake_run)

    code, out = quant_cli.run_paper_account_snapshot(account_id="research")

    assert code == 2
    assert out == "unexpected CLI failure\n"


def test_run_historical_prices_uses_strict_futu_qfq_json_contract(monkeypatch):
    seen = {}
    payload = '{"provider":"futu","symbols":["AAPL","SPY"]}\n'

    def fake_run(argv, **kwargs):
        seen["argv"] = argv
        seen["kwargs"] = kwargs
        return _FakeProc(0, payload, stderr="Futu lifecycle noise\n")

    monkeypatch.setattr(quant_cli.subprocess, "run", fake_run)

    code, out = quant_cli.run_historical_prices(
        ["AAPL", "SPY"],
        "2025-06-01",
        "2026-07-10",
    )

    assert code == 0
    assert out == payload
    assert seen["argv"][1:] == [
        "data",
        "prices",
        "--symbol",
        "AAPL",
        "--symbol",
        "SPY",
        "--start",
        "2025-06-01",
        "--end",
        "2026-07-10",
        "--provider",
        "futu",
        "--adjustment",
        "qfq",
        "--format",
        "json",
    ]
    assert seen["kwargs"]["stderr"] is subprocess.PIPE


def test_run_paper_strategy_observations_uses_bounded_read_only_json_contract(
    monkeypatch,
):
    seen = {}
    payload = '{"schema_version":"1.0","read_status":"empty","observations":[]}\n'

    def fake_run(argv, **kwargs):
        seen["argv"] = argv
        seen["kwargs"] = kwargs
        return _FakeProc(0, payload, stderr="diagnostic noise\n")

    monkeypatch.setattr(quant_cli.subprocess, "run", fake_run)

    code, out = quant_cli.run_paper_strategy_observations(
        from_date="2026-07-01",
        to_date="2026-07-12",
        signal_id="signal-abc123",
        limit=200,
    )

    assert code == 0
    assert out == payload
    assert seen["argv"][1:] == [
        "paper",
        "strategies",
        "observations",
        "--from-date",
        "2026-07-01",
        "--to-date",
        "2026-07-12",
        "--signal-id",
        "signal-abc123",
        "--limit",
        "200",
        "--format",
        "json",
    ]
    assert seen["kwargs"]["stderr"] is subprocess.PIPE


def test_run_paper_strategy_observations_omits_unspecified_filters(monkeypatch):
    seen = {}

    def fake_run(argv, **kwargs):
        seen["argv"] = argv
        return _FakeProc(0, "{}\n")

    monkeypatch.setattr(quant_cli.subprocess, "run", fake_run)

    quant_cli.run_paper_strategy_observations(limit=25)

    assert seen["argv"][1:] == [
        "paper",
        "strategies",
        "observations",
        "--limit",
        "25",
        "--format",
        "json",
    ]


def test_run_options_sample_scan_argv(monkeypatch):
    seen = {}

    def fake_run(argv, **kwargs):
        seen["argv"] = argv
        return _FakeProc(0, "candidates=1000\n")

    monkeypatch.setattr(quant_cli.subprocess, "run", fake_run)
    code, out = quant_cli.run_options_sample_scan()
    assert code == 0 and "candidates=1000" in out
    assert seen["argv"][1:] == ["options", "daily-scan", "--provider", "sample"]


def test_run_options_scan_default_argv_futu(monkeypatch):
    seen = {}

    def fake_run(argv, **kwargs):
        seen["argv"] = argv
        seen["kwargs"] = kwargs
        return _FakeProc(0, "candidates=1000\n")

    monkeypatch.setattr(quant_cli.subprocess, "run", fake_run)
    code, out = quant_cli.run_options_scan()
    assert code == 0
    assert seen["argv"][1:] == ["options", "daily-scan", "--provider", "futu"]
    assert seen["kwargs"]["timeout"] == 3600


def test_run_factor_lab_default_argv_futu(monkeypatch):
    seen = {}

    def fake_run(argv, **kwargs):
        seen["argv"] = argv
        return _FakeProc(0, "cross_rows=5 timing_rows=5\n")

    monkeypatch.setattr(quant_cli.subprocess, "run", fake_run)
    code, out = quant_cli.run_factor_lab()
    assert code == 0
    assert seen["argv"][1:] == ["factor", "refresh-lab", "--provider", "futu"]


@pytest.mark.skipif(
    True,
    reason="manual — requires working quant-system environment; run with --no-skip to verify live",
)
def test_run_doctor_integration_real():
    code, out = quant_cli.run_doctor()
    assert code == 0
    assert "safety.dry_run=" in out


def test_backend_env_file_resolves_from_deployment_mirror_layout(monkeypatch, tmp_path):
    monkeypatch.delenv("HQA_BACKEND_ENV_FILE", raising=False)
    # mirror HQA sits beside the platform mirror inside agent-v02-work
    mirror_hqa = tmp_path / "agent-v02-work" / "Hermes-quant-agent"
    platform_env = (
        tmp_path
        / "agent-v02-work"
        / "ai-quant-platform"
        / "data"
        / "_runtime"
        / "agent-v0.2-backend.env"
    )
    platform_env.parent.mkdir(parents=True)
    platform_env.write_text("QS_DATABASE_ENABLED=true\n")
    monkeypatch.setattr(config, "REPO_DIR", mirror_hqa)

    assert quant_cli._backend_env_file() == platform_env
