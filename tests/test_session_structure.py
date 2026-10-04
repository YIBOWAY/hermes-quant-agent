from __future__ import annotations

import ast
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

import pytest

from hqa import config, session_structure


REPO = Path(__file__).resolve().parent.parent
NOW = "2026-08-31T00:00:00Z"
OUT_OF_SCOPE = (
    "gex",
    "call_wall",
    "put_wall",
    "zero_gamma",
    "fvg",
    "bos",
    "choch",
    "buy_sell_score",
)


def _bar(**changes: Any) -> dict[str, Any]:
    bar = {"open": 9, "high": 10, "low": 8, "close": 9, "volume": 100}
    bar.update(changes)
    return bar


def _read_one(path: Path) -> dict[str, Any]:
    raw = path.read_text(encoding="utf-8")
    lines = raw.splitlines()
    assert raw.endswith("\n")
    assert len(lines) == 1

    def reject_constant(value: str) -> None:
        raise AssertionError(f"non-finite JSON output: {value}")

    record = json.loads(lines[0], parse_constant=reject_constant)
    assert lines[0] == json.dumps(
        record,
        ensure_ascii=False,
        sort_keys=True,
        allow_nan=False,
    )
    return record


def _run(tmp_path: Path, bars: Any) -> tuple[int, dict[str, Any]]:
    log_path = tmp_path / "session_structure.jsonl"
    exit_code, artifact = session_structure.run(
        bars,
        symbol="SPY",
        log_path=log_path,
        now_iso=lambda: NOW,
    )
    assert _read_one(log_path) == artifact
    return exit_code, artifact


def test_golden_vwap_session_range_and_scope_claims_fail_closed(tmp_path: Path) -> None:
    exit_code, artifact = _run(
        tmp_path,
        [
            _bar(high=10, low=8, close=9, volume=100),
            _bar(open=11, high=12, low=10, close=11, volume=100),
            _bar(open=10, high=11, low=9, close=10, volume=200),
        ],
    )

    assert exit_code == 0
    assert artifact["contract"] == "hqa.session_structure/v1"
    assert artifact["schema_version"] == "1.0"
    assert artifact["status"] == "computed"
    assert artifact["scope"] == "full_session"
    assert artifact["session_date"] is None
    assert artifact["proposal_only"] is True
    assert artifact["trading_allowed"] is False
    assert artifact["vwap"] == 10.0
    assert artifact["session_high"] == 12.0
    assert artifact["session_low"] == 8.0
    assert artifact["opening_range"] == {
        "status": "unavailable",
        "high": None,
        "low": None,
        "reason": "timestamps_missing",
    }
    assert artifact["premarket"] == {
        "status": "unavailable",
        "high": None,
        "low": None,
        "reason": "timestamps_missing",
    }
    for key in OUT_OF_SCOPE:
        assert artifact[key] == {"status": "unavailable", "reason": "not_in_scope"}


@pytest.mark.parametrize(
    ("bars", "reason"),
    (
        ([], "bars_empty"),
        ([{"open": 9, "high": 10, "low": 8, "close": 9}], "bar_missing_keys"),
        ([_bar(high=7, low=8)], "bar_high_below_low"),
        ([_bar(close=float("nan"))], "bar_non_finite"),
    ),
)
def test_invalid_bars_write_unavailable_artifact_and_exit_2(
    tmp_path: Path,
    bars: Any,
    reason: str,
) -> None:
    exit_code, artifact = _run(tmp_path, bars)

    assert exit_code == 2
    assert artifact["status"] == "unavailable"
    assert artifact["reason_codes"] == [reason]
    assert artifact["vwap"] is None
    assert artifact["session_high"] is None
    assert artifact["session_low"] is None


@pytest.mark.parametrize(
    ("raw", "reason"),
    (
        (
            '[{"open":9,"open":8,"high":10,"low":8,"close":9,"volume":100}]',
            "duplicate_json_key",
        ),
        (
            '[{"open":9,"high":10,"low":8,"close":NaN,"volume":100}]',
            "non_finite_json_number",
        ),
        (
            '[{"open":9,"high":10,"low":8,"close":Infinity,"volume":100}]',
            "non_finite_json_number",
        ),
        (
            '[{"open":9,"high":10,"low":8,"close":9,"volume":100,"extra":1}]',
            "bar_extra_keys",
        ),
        (
            '[{"open":9,"high":10,"low":8,"close":9,"volume":100,'
            '"timestamp":"2026-08-28T13:30:00+00:00"}]',
            "bar_timestamp_invalid",
        ),
    ),
)
def test_cli_rejects_strict_json_and_extra_keys_with_an_artifact(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    raw: str,
    reason: str,
) -> None:
    bars_path = tmp_path / "bars.json"
    log_path = tmp_path / "session_structure.jsonl"
    bars_path.write_text(raw, encoding="utf-8")

    exit_code = session_structure.main(
        ["--bars", str(bars_path), "--symbol", "SPY", "--log", str(log_path)]
    )

    captured = capsys.readouterr()
    assert exit_code == 2
    assert reason in captured.err
    artifact = _read_one(log_path)
    assert artifact["status"] == "unavailable"
    assert artifact["reason_codes"] == [reason]


def test_zero_volume_keeps_range_and_marks_vwap_unavailable(tmp_path: Path) -> None:
    exit_code, artifact = _run(
        tmp_path,
        [_bar(high=10, low=8, volume=0), _bar(high=12, low=9, volume=0)],
    )

    assert exit_code == 0
    assert artifact["status"] == "computed"
    assert artifact["vwap"] is None
    assert "vwap_zero_total_volume" in artifact["reason_codes"]
    assert artifact["session_high"] == 12.0
    assert artifact["session_low"] == 8.0


@pytest.mark.parametrize(
    "bars",
    (
        [_bar(session="premarket")],
        [_bar(timestamp="2026-08-28T12:00:00Z")],
    ),
)
def test_opening_range_and_premarket_use_new_york_time(
    tmp_path: Path,
    bars: list[dict[str, Any]],
) -> None:
    premarket_exit, premarket_artifact = _run(tmp_path, bars)
    assert premarket_exit == 0
    assert premarket_artifact["premarket"] == {
        "status": "computed",
        "high": 10.0,
        "low": 8.0,
        "reason": None,
    }

    or_log = tmp_path / "opening_range.jsonl"
    or_exit, or_artifact = session_structure.run(
        [
            _bar(
                high=10,
                low=8,
                timestamp="2026-08-28T13:30:00Z",
            ),
            _bar(
                high=12,
                low=9,
                timestamp="2026-08-28T13:45:00Z",
            ),
        ],
        symbol="SPY",
        log_path=or_log,
        now_iso=lambda: NOW,
    )
    assert _read_one(or_log) == or_artifact
    assert or_exit == 0
    assert or_artifact["opening_range"] == {
        "status": "computed",
        "high": 12.0,
        "low": 8.0,
        "reason": None,
    }
    assert or_artifact["premarket"] == {
        "status": "unavailable",
        "high": None,
        "low": None,
        "reason": "empty_window",
    }


@pytest.mark.parametrize(
    ("bars", "reason"),
    (
        (
            [
                _bar(timestamp="2026-08-28T13:30:00Z"),
                _bar(timestamp=None),
            ],
            "timestamps_missing",
        ),
        ([_bar(timestamp="2026-08-28T12:00:00Z")], "not_us_rth_window"),
        (
            [
                _bar(timestamp="2026-08-28T14:30:00Z"),
                _bar(timestamp="2026-08-28T15:00:00Z"),
            ],
            "empty_window",
        ),
    ),
)
def test_opening_range_unavailable_reason_is_explicit(
    tmp_path: Path,
    bars: list[dict[str, Any]],
    reason: str,
) -> None:
    exit_code, artifact = _run(tmp_path, bars)
    assert exit_code == 0
    assert artifact["status"] == "computed"
    assert artifact["session_date"] == "2026-08-28"
    assert artifact["vwap"] == 9.0
    assert artifact["opening_range"] == {
        "status": "unavailable",
        "high": None,
        "low": None,
        "reason": reason,
    }


def test_full_session_scope_includes_premarket_and_rth(tmp_path: Path) -> None:
    exit_code, artifact = _run(
        tmp_path,
        [
            _bar(
                high=15,
                low=7,
                close=8,
                timestamp="2026-08-28T12:00:00Z",
            ),
            _bar(
                high=12,
                low=8,
                close=10,
                timestamp="2026-08-28T13:30:00Z",
            ),
        ],
    )

    assert exit_code == 0
    assert artifact["scope"] == "full_session"
    assert artifact["session_date"] == "2026-08-28"
    assert artifact["vwap"] == 10.0
    assert artifact["session_high"] == 15.0
    assert artifact["session_low"] == 7.0
    assert artifact["premarket"] == {
        "status": "computed",
        "high": 15.0,
        "low": 7.0,
        "reason": None,
    }
    assert artifact["opening_range"] == {
        "status": "computed",
        "high": 12.0,
        "low": 8.0,
        "reason": None,
    }


def test_cross_new_york_session_dates_fail_closed(tmp_path: Path) -> None:
    exit_code, artifact = _run(
        tmp_path,
        [
            _bar(timestamp="2026-08-28T13:30:00Z"),
            _bar(timestamp="2026-08-29T13:30:00Z"),
        ],
    )

    assert exit_code == 2
    assert artifact["scope"] == "full_session"
    assert artifact["session_date"] is None
    assert artifact["status"] == "unavailable"
    assert artifact["reason_codes"] == ["multiple_session_dates"]
    assert artifact["vwap"] is None
    assert artifact["session_high"] is None
    assert artifact["session_low"] is None


def test_main_defaults_to_log_dir_and_does_not_call_network(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    bars_path = tmp_path / "bars.json"
    bars_path.write_text(json.dumps([_bar()]), encoding="utf-8")
    appended: list[Path] = []
    original_append = session_structure.runlog.append_jsonl

    def append_spy(record: dict[str, Any], path: Path) -> None:
        appended.append(path)
        original_append(record, path)

    monkeypatch.setattr(config, "LOG_DIR", tmp_path)
    monkeypatch.setattr(session_structure.runlog, "append_jsonl", append_spy)

    assert session_structure.main(["--bars", str(bars_path), "--symbol", "SPY"]) == 0
    assert appended == [tmp_path / "session_structure.jsonl"]
    assert _read_one(appended[0])["status"] == "computed"

    tree = ast.parse(Path(session_structure.__file__).read_text(encoding="utf-8"))
    imported: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            imported.add((node.module or "").split(".")[0])
            imported.update(alias.name.split(".")[0] for alias in node.names)
    assert imported.isdisjoint(
        {
            "requests",
            "urllib",
            "futu",
            "yfinance",
            "subprocess",
            "quant_cli",
            "paper_account_source",
        }
    )


def test_python_module_cli_writes_one_artifact(tmp_path: Path) -> None:
    bars_path = tmp_path / "bars.json"
    log_path = tmp_path / "session_structure.jsonl"
    bars_path.write_text(json.dumps([_bar()]), encoding="utf-8")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "hqa.session_structure",
            "--bars",
            str(bars_path),
            "--symbol",
            "SPY",
            "--log",
            str(log_path),
        ],
        cwd=REPO,
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0, result.stdout + result.stderr
    assert json.loads(result.stdout)["status"] == "computed"
    assert _read_one(log_path)["symbol"] == "SPY"
