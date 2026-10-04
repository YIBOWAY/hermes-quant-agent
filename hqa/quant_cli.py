from __future__ import annotations

import os
import shlex
import subprocess
from pathlib import Path
from typing import Optional

from hqa import config


def _run(
    args: list[str],
    bin_path: Optional[Path] = None,
    cwd: Optional[Path] = None,
    timeout: int = 300,
    merge_stderr: bool = True,
) -> tuple[int, str]:
    bin_path = bin_path or config.QUANT_SYSTEM_BIN
    cwd = cwd or config.AIQP_DIR
    proc = subprocess.run(
        [str(bin_path), *args],
        cwd=str(cwd),
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT if merge_stderr else subprocess.PIPE,
        text=True,
        timeout=timeout,
    )
    output = proc.stdout
    if not merge_stderr and proc.returncode != 0 and not output.strip():
        output = proc.stderr or ""
    return proc.returncode, output


def _backend_env_file() -> Optional[Path]:
    """The deployed backend env that carries the canonical-DB credentials.

    Sourcing it makes ``paper account-show`` read the same Postgres paper
    account the backend serves; without it the CLI falls back to the frozen
    file ledger and the duty ledger probe reports a split. The file is
    resolved from the main checkout layout and from the deployment mirror
    layout (where this package lives beside the platform mirror).
    """
    raw = os.environ.get("HQA_BACKEND_ENV_FILE", "").strip()
    if raw:
        candidate = Path(raw)
        return candidate if candidate.is_file() else None
    candidates = (
        config.REPO_DIR
        / "data"
        / "_runtime"
        / "agent-v02-work"
        / "ai-quant-platform"
        / "data"
        / "_runtime"
        / "agent-v0.2-backend.env",
        config.REPO_DIR.parent
        / "ai-quant-platform"
        / "data"
        / "_runtime"
        / "agent-v0.2-backend.env",
    )
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    return None


def run_doctor(
    bin_path: Optional[Path] = None, cwd: Optional[Path] = None
) -> tuple[int, str]:
    return _run(["doctor", "--json"], bin_path=bin_path, cwd=cwd)


def run_paper_account_snapshot(
    account_id: str = "default",
    bin_path: Optional[Path] = None,
    cwd: Optional[Path] = None,
) -> tuple[int, str]:
    """Read the platform's unified paper snapshot with parseable JSON stdout."""
    args = [
        "paper",
        "account-show",
        "--account",
        account_id,
        "--format",
        "json",
    ]
    env_file = _backend_env_file()
    if env_file is None:
        return _run(args, bin_path=bin_path, cwd=cwd, merge_stderr=False)
    # The backend env embeds a keychain command substitution for the DB
    # password, so it must be sourced by a shell, not parsed as dotenv.
    resolved_bin = str(bin_path or config.QUANT_SYSTEM_BIN)
    script = "set -a; . {env}; set +a; exec {bin} {args}".format(
        env=shlex.quote(str(env_file)),
        bin=shlex.quote(resolved_bin),
        args=" ".join(shlex.quote(part) for part in args),
    )
    return _run(
        ["-c", script],
        bin_path=Path("/bin/bash"),
        cwd=cwd,
        merge_stderr=False,
    )


def run_historical_prices(
    symbols: list[str],
    start: str,
    end: str,
    provider: str = "futu",
    adjustment: str = "qfq",
    bin_path: Optional[Path] = None,
    cwd: Optional[Path] = None,
) -> tuple[int, str]:
    """Read strict multi-symbol daily history with parseable JSON stdout."""
    args = ["data", "prices"]
    for symbol in symbols:
        args.extend(["--symbol", symbol])
    args.extend(
        [
            "--start",
            start,
            "--end",
            end,
            "--provider",
            provider,
            "--adjustment",
            adjustment,
            "--format",
            "json",
        ]
    )
    return _run(
        args,
        bin_path=bin_path,
        cwd=cwd,
        merge_stderr=False,
    )


def run_paper_strategy_observations(
    *,
    from_date: Optional[str] = None,
    to_date: Optional[str] = None,
    signal_id: Optional[str] = None,
    limit: int = 200,
    bin_path: Optional[Path] = None,
    cwd: Optional[Path] = None,
) -> tuple[int, str]:
    """Read bounded paper-strategy signal/execution facts as clean JSON."""
    args = ["paper", "strategies", "observations"]
    if from_date is not None:
        args.extend(["--from-date", from_date])
    if to_date is not None:
        args.extend(["--to-date", to_date])
    if signal_id is not None:
        args.extend(["--signal-id", signal_id])
    args.extend(["--limit", str(limit), "--format", "json"])
    return _run(
        args,
        bin_path=bin_path,
        cwd=cwd,
        merge_stderr=False,
    )


def run_options_sample_scan(
    bin_path: Optional[Path] = None, cwd: Optional[Path] = None
) -> tuple[int, str]:
    return _run(
        ["options", "daily-scan", "--provider", "sample"], bin_path=bin_path, cwd=cwd
    )


def run_options_scan(
    provider: str = "futu",
    bin_path: Optional[Path] = None,
    cwd: Optional[Path] = None,
    timeout: int = 3600,
) -> tuple[int, str]:
    return _run(
        ["options", "daily-scan", "--provider", provider],
        bin_path=bin_path,
        cwd=cwd,
        timeout=timeout,
    )


def run_factor_lab(
    provider: str = "futu", bin_path: Optional[Path] = None, cwd: Optional[Path] = None
) -> tuple[int, str]:
    return _run(
        ["factor", "refresh-lab", "--provider", provider], bin_path=bin_path, cwd=cwd
    )
