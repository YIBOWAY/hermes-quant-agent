import os
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]


def test_narrow_company_install_is_repeatable_and_does_not_install_schedulers(tmp_path):
    platform = tmp_path / "platform"
    module = platform / "src/quant_system/research/company_research_cli.py"
    module.parent.mkdir(parents=True)
    module.write_text("# installation fixture only\n")
    hermes = tmp_path / "hermes"
    command = [sys.executable, str(ROOT / "scripts/install_company_research.py"),
               "--platform", str(platform), "--hermes-home", str(hermes)]
    subprocess.run(command, check=True, capture_output=True)
    wrapper = hermes / "scripts/hqa-company-research.sh"
    skill = hermes / "skills/hqa-company-research/SKILL.md"
    before = {p: p.read_bytes() for p in (wrapper, skill)}
    assert str(platform) in wrapper.read_text()
    assert "__HQA_" not in skill.read_text()
    assert "__HERMES_" not in skill.read_text()
    assert wrapper.stat().st_mode & 0o777 == 0o700
    assert skill.stat().st_mode & 0o777 == 0o600
    subprocess.run(command, check=True, capture_output=True)
    assert before == {p: p.read_bytes() for p in before}
    assert not list(hermes.rglob("*.plist"))
    assert not list(hermes.rglob("*.bak.*"))


def test_company_wrapper_rejects_order_before_loading_environment():
    result = subprocess.run(["bash", str(ROOT / "scripts/hqa-company-research.sh"), "order", "buy"],
                            capture_output=True, text=True,
                            env={**os.environ, "QS_AGENT_V02_BACKEND_ENV_FILE": "/nonexistent.env"})
    assert result.returncode == 78
    assert "company_cli_arguments_invalid" in result.stdout


def test_skill_keeps_company_observations_out_of_automatic_activation():
    body = (ROOT / "skills/hermes/hqa-company-research/SKILL.md").read_text()
    assert "pit_backtest_ready=false" in body
    assert "不自动创建因子、回测或模拟仓" in body
    assert "show NVDA" in body and "refresh NVDA" in body
