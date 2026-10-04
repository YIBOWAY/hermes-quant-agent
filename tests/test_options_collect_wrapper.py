from __future__ import annotations

import os
import subprocess
from pathlib import Path


REPO = Path(__file__).resolve().parents[1]


def _run_installed_wrapper(tmp_path: Path, *, weekday: int) -> list[str]:
    fake_repo = tmp_path / "repo"
    runtime_platform = (
        fake_repo / "data" / "_runtime" / "agent-v02-work" / "ai-quant-platform"
    )
    quant_system = runtime_platform / "ai-quant" / "bin" / "quant-system"
    quant_system.parent.mkdir(parents=True)
    quant_system.write_text(
        "#!/bin/bash\n"
        "set -euo pipefail\n"
        "printf '%s\\n' \"$*\" >> \"$CALLS_FILE\"\n",
        encoding="utf-8",
    )
    quant_system.chmod(0o755)

    fake_bin = tmp_path / "bin"
    fake_bin.mkdir()
    fake_date = fake_bin / "date"
    fake_date.write_text(
        "#!/bin/bash\n"
        "set -euo pipefail\n"
        'test "${TZ:-}" = "Asia/Shanghai"\n'
        'printf "%s\\n" "$FAKE_WEEKDAY"\n',
        encoding="utf-8",
    )
    fake_date.chmod(0o755)

    wrapper = tmp_path / "hqa-options-collect.sh"
    source = (REPO / "scripts" / "hermes" / wrapper.name).read_text(encoding="utf-8")
    wrapper.write_text(
        source.replace("__HQA_PLATFORM_DIR__", str(runtime_platform)),
        encoding="utf-8",
    )
    wrapper.chmod(0o755)

    calls_file = tmp_path / "calls.txt"
    result = subprocess.run(
        ["/bin/bash", str(wrapper)],
        cwd=REPO,
        env={
            **os.environ,
            "CALLS_FILE": str(calls_file),
            "FAKE_WEEKDAY": str(weekday),
            "PATH": f"{fake_bin}:{os.environ['PATH']}",
        },
        capture_output=True,
        text=True,
        timeout=10,
    )

    assert result.returncode == 0, result.stderr
    return calls_file.read_text(encoding="utf-8").splitlines()


def test_options_collect_runs_only_curated_universe_on_weekdays(tmp_path: Path) -> None:
    calls = _run_installed_wrapper(tmp_path, weekday=1)
    runtime_platform = (
        tmp_path / "repo" / "data" / "_runtime" / "agent-v02-work" / "ai-quant-platform"
    )

    assert calls == [
        " ".join(
            [
                "options daily-task",
                "--provider futu",
                "--top 34",
                "--universe-source existing",
                f"--universe-path {runtime_platform / 'data/options_universe/curated_wheel.csv'}",
                f"--output-dir {runtime_platform / 'data/options_scans'}",
            ]
        )
    ]


def test_options_collect_runs_curated_then_separate_wide_scan_on_saturday(
    tmp_path: Path,
) -> None:
    calls = _run_installed_wrapper(tmp_path, weekday=6)
    runtime_platform = (
        tmp_path / "repo" / "data" / "_runtime" / "agent-v02-work" / "ai-quant-platform"
    )

    assert calls == [
        " ".join(
            [
                "options daily-task",
                "--provider futu",
                "--top 34",
                "--universe-source existing",
                f"--universe-path {runtime_platform / 'data/options_universe/curated_wheel.csv'}",
                f"--output-dir {runtime_platform / 'data/options_scans'}",
            ]
        ),
        " ".join(
            [
                "options daily-task",
                "--provider futu",
                "--top 100",
                "--universe-source public",
                f"--universe-path {runtime_platform / 'data/options_universe/sp500_nasdaq100.csv'}",
                f"--iv-history-dir {runtime_platform / 'data/options_scans/iv_history'}",
                f"--output-dir {runtime_platform / 'data/options_scans/wide'}",
            ]
        ),
    ]
