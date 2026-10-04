"""Exercise the real shell publisher with a sealed intake and fixed clock."""
import json
import os
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


def _fixture(tmp_path):
    root = Path(__file__).resolve().parents[1]
    intake = tmp_path / "intake"
    intake.write_text('#!/bin/sh\nprintf \'{"ok":true,"id":"%s"}\\n\' "$TEST_REPORT_ID"\n')
    intake.chmod(0o700)
    clock = tmp_path / "date"
    clock.write_text('#!/bin/sh\ncase "$1" in\n+%F) echo 2026-09-20;;\n*) echo 2026-09-20-1200;;\nesac\n')
    clock.chmod(0o700)
    receipts = tmp_path / "receipts"
    script = tmp_path / "snapshot.sh"
    source = (root / "scripts/hqa-daily-reconciliation.sh").read_text()
    source = source.replace('INTAKE="$HOME/.hermes/scripts/hqa-research-intake.sh"', f'INTAKE="{intake}"')
    source = source.replace('RECEIPTS_DIR="$REPO_ROOT/output/grok-bot-team/receipts"', f'RECEIPTS_DIR="{receipts}"')
    script.write_text(source)
    return script, receipts, {**os.environ, "PATH": f"{tmp_path}:{os.environ['PATH']}"}


def _run(script, env, identity):
    subprocess.run(["bash", str(script)], env={**env, "TEST_REPORT_ID": str(identity)}, check=True, capture_output=True)


def test_repeated_same_minute_snapshots_never_overwrite(tmp_path):
    script, receipts, env = _fixture(tmp_path)
    for identity in range(4):
        _run(script, env, identity)
    files = list(receipts.glob("*.json"))
    assert len(files) == 4
    assert {json.loads(p.read_text())["id"] for p in files} == {"0", "1", "2", "3"}
    assert not list(receipts.glob(".sync-report-*"))


def test_concurrent_snapshots_are_published_without_replacement(tmp_path):
    script, receipts, env = _fixture(tmp_path)
    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(lambda i: _run(script, env, i), range(8)))
    files = list(receipts.glob("*.json"))
    assert len(files) == 8
    assert {json.loads(p.read_text())["id"] for p in files} == {str(i) for i in range(8)}
