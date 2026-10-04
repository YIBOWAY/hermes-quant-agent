"""Deterministic session-structure artifact from caller-supplied OHLCV bars."""

from __future__ import annotations

import argparse
import json
import math
import sys
from datetime import datetime, time, timezone
from pathlib import Path
from typing import Any, Callable
from zoneinfo import ZoneInfo

from hqa import config, runlog


CONTRACT = "hqa.session_structure/v1"
SCHEMA_VERSION = "1.0"
_REQUIRED_BAR_FIELDS = frozenset({"open", "high", "low", "close", "volume"})
_ALLOWED_BAR_FIELDS = _REQUIRED_BAR_FIELDS | {"timestamp", "session"}
_OUT_OF_SCOPE_FIELDS = (
    "gex",
    "call_wall",
    "put_wall",
    "zero_gamma",
    "fvg",
    "bos",
    "choch",
    "buy_sell_score",
)
_NEW_YORK = ZoneInfo("America/New_York")
_PREMARKET_START = time(4, 0)
_RTH_START = time(9, 30)
_OPENING_RANGE_END = time(10, 0)
_RTH_END = time(16, 0)


class SessionStructureInputError(ValueError):
    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code


class SessionStructureWriteError(RuntimeError):
    pass


def _fail(code: str, message: str) -> SessionStructureInputError:
    return SessionStructureInputError(code, message)


def _reject_constant(value: str) -> None:
    raise _fail("non_finite_json_number", f"non-finite JSON number: {value}")


def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    document: dict[str, Any] = {}
    for key, value in pairs:
        if key in document:
            raise _fail("duplicate_json_key", f"duplicate JSON key: {key}")
        document[key] = value
    return document


def parse_bars_json(raw: str) -> Any:
    try:
        return json.loads(
            raw,
            parse_constant=_reject_constant,
            object_pairs_hook=_unique_object,
        )
    except SessionStructureInputError:
        raise
    except (json.JSONDecodeError, TypeError, ValueError, RecursionError) as exc:
        raise _fail("bars_json_invalid", f"bars file is invalid JSON: {exc}") from exc


def _finite_number(value: Any, *, path: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise _fail("bar_non_finite", f"{path} must be a finite number")
    try:
        number = float(value)
    except (OverflowError, TypeError, ValueError) as exc:
        raise _fail("bar_non_finite", f"{path} must be a finite number") from exc
    if not math.isfinite(number):
        raise _fail("bar_non_finite", f"{path} must be a finite number")
    return number


def _timestamp(value: Any, *, path: str) -> datetime | None:
    if value is None:
        return None
    if not isinstance(value, str) or not value:
        raise _fail("bar_timestamp_invalid", f"{path} must be canonical UTC Z")
    try:
        parsed = datetime.fromisoformat(value[:-1] + "+00:00")
    except (TypeError, ValueError) as exc:
        raise _fail("bar_timestamp_invalid", f"{path} must be canonical UTC Z") from exc
    canonical = parsed.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    if canonical != value:
        raise _fail("bar_timestamp_invalid", f"{path} must be canonical UTC Z")
    return parsed.astimezone(timezone.utc)


def _validate_bars(bars: Any) -> list[dict[str, Any]]:
    if not isinstance(bars, list):
        raise _fail("bars_not_array", "bars must be a JSON array")
    if not bars:
        raise _fail("bars_empty", "bars must contain at least one finite bar")

    normalized: list[dict[str, Any]] = []
    for index, bar in enumerate(bars):
        path = f"bars[{index}]"
        if not isinstance(bar, dict):
            raise _fail("bar_not_object", f"{path} must be an object")
        extra = set(bar) - _ALLOWED_BAR_FIELDS
        if extra:
            names = ", ".join(sorted(str(key) for key in extra))
            raise _fail("bar_extra_keys", f"{path} has unsupported keys: {names}")
        missing = _REQUIRED_BAR_FIELDS - set(bar)
        if missing:
            names = ", ".join(sorted(missing))
            raise _fail("bar_missing_keys", f"{path} missing required keys: {names}")

        values = {
            field: _finite_number(bar[field], path=f"{path}.{field}")
            for field in _REQUIRED_BAR_FIELDS
        }
        if values["volume"] < 0:
            raise _fail("bar_volume_negative", f"{path}.volume must be non-negative")
        if values["high"] < values["low"]:
            raise _fail("bar_high_below_low", f"{path}.high must be >= low")
        session = bar.get("session")
        if "session" in bar and session != "premarket":
            raise _fail(
                "bar_session_invalid",
                f"{path}.session must be 'premarket' when provided",
            )
        normalized.append(
            {
                **values,
                "timestamp": _timestamp(bar.get("timestamp"), path=f"{path}.timestamp"),
                "session": session,
            }
        )
    return normalized


def _range(values: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "status": "computed",
        "high": max(bar["high"] for bar in values),
        "low": min(bar["low"] for bar in values),
        "reason": None,
    }


def _range_unavailable(reason: str) -> dict[str, Any]:
    return {"status": "unavailable", "high": None, "low": None, "reason": reason}


def _opening_range(bars: list[dict[str, Any]]) -> dict[str, Any]:
    if any(bar["timestamp"] is None for bar in bars):
        return _range_unavailable("timestamps_missing")
    localized = [
        (bar, bar["timestamp"].astimezone(_NEW_YORK))
        for bar in bars
        if bar["timestamp"] is not None
    ]
    rth = [
        pair
        for pair in localized
        if _RTH_START <= pair[1].time() < _RTH_END
    ]
    if not rth:
        return _range_unavailable("not_us_rth_window")
    session_date = min(rth, key=lambda pair: pair[1])[1].date()
    opening = [
        bar
        for bar, local in localized
        if local.date() == session_date
        and _RTH_START <= local.time() < _OPENING_RANGE_END
    ]
    return _range(opening) if opening else _range_unavailable("empty_window")


def _premarket_range(bars: list[dict[str, Any]]) -> dict[str, Any]:
    eligible: list[dict[str, Any]] = []
    missing_timestamp = False
    for bar in bars:
        if bar["session"] == "premarket":
            eligible.append(bar)
            continue
        timestamp = bar["timestamp"]
        if timestamp is None:
            missing_timestamp = True
            continue
        local_time = timestamp.astimezone(_NEW_YORK).time()
        if _PREMARKET_START <= local_time < _RTH_START:
            eligible.append(bar)
    if eligible:
        return _range(eligible)
    return _range_unavailable(
        "timestamps_missing" if missing_timestamp else "empty_window"
    )


def _not_in_scope() -> dict[str, str]:
    return {"status": "unavailable", "reason": "not_in_scope"}


def _base_artifact(
    *, symbol: str, generated_at: str, session_date: str | None
) -> dict[str, Any]:
    return {
        "contract": CONTRACT,
        "schema_version": SCHEMA_VERSION,
        "ts": generated_at,
        "job": "session-structure",
        "symbol": symbol,
        "scope": "full_session",
        "session_date": session_date,
        "proposal_only": True,
        "trading_allowed": False,
        **{field: _not_in_scope() for field in _OUT_OF_SCOPE_FIELDS},
    }


def _normalized_symbol(symbol: Any) -> str:
    if not isinstance(symbol, str) or not symbol.strip() or len(symbol.strip()) > 64:
        raise _fail("symbol_invalid", "symbol must be a non-empty string up to 64 chars")
    try:
        symbol.strip().encode("utf-8", errors="strict")
    except UnicodeEncodeError as exc:
        raise _fail("symbol_invalid", "symbol contains invalid unicode") from exc
    return symbol.strip().upper()


def compute_session_structure(
    bars: Any,
    *,
    symbol: str,
    generated_at: str,
) -> dict[str, Any]:
    normalized_symbol = _normalized_symbol(symbol)
    normalized = _validate_bars(bars)
    session_dates = {
        bar["timestamp"].astimezone(_NEW_YORK).date()
        for bar in normalized
        if bar["timestamp"] is not None
    }
    if len(session_dates) > 1:
        raise _fail(
            "multiple_session_dates",
            "timestamped bars must belong to one America/New_York session date",
        )
    session_date = next(iter(session_dates)).isoformat() if session_dates else None
    try:
        session_high = max(bar["high"] for bar in normalized)
        session_low = min(bar["low"] for bar in normalized)
        total_volume = math.fsum(bar["volume"] for bar in normalized)
        weighted_values = []
        for bar in normalized:
            typical = math.fsum((bar["high"], bar["low"], bar["close"])) / 3.0
            weighted = typical * bar["volume"]
            if not math.isfinite(typical) or not math.isfinite(weighted):
                raise ArithmeticError("derived VWAP input is non-finite")
            weighted_values.append(weighted)
        weighted_sum = math.fsum(weighted_values)
    except (ArithmeticError, OverflowError, ValueError) as exc:
        raise _fail(
            "session_structure_derived_non_finite",
            f"derived session structure is non-finite: {exc}",
        ) from exc

    vwap = None if total_volume == 0 else weighted_sum / total_volume
    if vwap is not None and not math.isfinite(vwap):
        raise _fail(
            "session_structure_derived_non_finite",
            "derived VWAP is non-finite",
        )
    opening_range = _opening_range(normalized)
    premarket = _premarket_range(normalized)
    reason_codes: list[str] = []
    if vwap is None:
        reason_codes.append("vwap_zero_total_volume")
    if opening_range["status"] == "unavailable":
        reason_codes.append(f"opening_range_{opening_range['reason']}")
    if premarket["status"] == "unavailable":
        reason_codes.append(f"premarket_{premarket['reason']}")

    return {
        **_base_artifact(
            symbol=normalized_symbol,
            generated_at=generated_at,
            session_date=session_date,
        ),
        "status": "computed",
        "reason_codes": reason_codes,
        "vwap": vwap,
        "session_high": session_high,
        "session_low": session_low,
        "opening_range": opening_range,
        "premarket": premarket,
        "error": None,
    }


def _unavailable_artifact(
    *,
    symbol: Any,
    generated_at: str,
    error: SessionStructureInputError,
) -> dict[str, Any]:
    display_symbol = symbol.strip().upper() if isinstance(symbol, str) else "<invalid>"
    return {
        **_base_artifact(
            symbol=display_symbol,
            generated_at=generated_at,
            session_date=None,
        ),
        "status": "unavailable",
        "reason_codes": [error.code],
        "vwap": None,
        "session_high": None,
        "session_low": None,
        "opening_range": _range_unavailable("input_invalid"),
        "premarket": _range_unavailable("input_invalid"),
        "error": {"code": error.code, "message": str(error)},
    }


def run(
    bars: Any,
    *,
    symbol: str,
    log_path: Path,
    now_iso: Callable[[], str] = runlog.utc_now_iso,
    input_error: SessionStructureInputError | None = None,
) -> tuple[int, dict[str, Any]]:
    generated_at = now_iso()
    try:
        if input_error is not None:
            raise input_error
        artifact = compute_session_structure(
            bars,
            symbol=symbol,
            generated_at=generated_at,
        )
        exit_code = 0
    except SessionStructureInputError as exc:
        artifact = _unavailable_artifact(
            symbol=symbol,
            generated_at=generated_at,
            error=exc,
        )
        exit_code = 2
    try:
        runlog.append_jsonl(artifact, log_path)
    except (OSError, TypeError, ValueError, UnicodeError, RecursionError) as exc:
        raise SessionStructureWriteError(f"session structure artifact write failed: {exc}") from exc
    return exit_code, artifact


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Compute read-only session structure from caller-supplied OHLCV"
    )
    parser.add_argument("--bars", required=True, help="JSON array of OHLCV bars")
    parser.add_argument("--symbol", required=True)
    parser.add_argument(
        "--log",
        default=str(config.LOG_DIR / "session_structure.jsonl"),
    )
    args = parser.parse_args(argv)

    input_error: SessionStructureInputError | None = None
    bars: Any = None
    try:
        raw = Path(args.bars).read_text(encoding="utf-8")
        bars = parse_bars_json(raw)
    except SessionStructureInputError as exc:
        input_error = exc
    except (OSError, UnicodeError) as exc:
        input_error = _fail("bars_file_unreadable", f"bars file is unreadable: {exc}")

    try:
        exit_code, artifact = run(
            bars,
            symbol=args.symbol,
            log_path=Path(args.log),
            input_error=input_error,
        )
    except SessionStructureWriteError as exc:
        print(f"session_structure_write_error: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(artifact, ensure_ascii=False, sort_keys=True, allow_nan=False))
    if exit_code != 0:
        error = artifact["error"]
        print(f"{error['code']}: {error['message']}", file=sys.stderr)
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
