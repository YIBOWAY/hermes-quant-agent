from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any, Optional

REPO_DIR = Path(__file__).resolve().parent.parent
AIQP_DIR = Path(
    os.environ.get("HQA_AIQP_DIR", "/Users/sunyibo/programs/ai-quant-platform")
)
QUANT_SYSTEM_BIN = Path(
    os.environ.get(
        "HQA_QUANT_SYSTEM_BIN", str(AIQP_DIR / "ai-quant" / "bin" / "quant-system")
    )
)
LOG_DIR = Path(os.environ.get("HQA_LOG_DIR", str(REPO_DIR / "logs")))
REVIEW_DIR = Path(os.environ.get("HQA_REVIEW_DIR", str(REPO_DIR / "review")))
PREDICTION_DIR = Path(
    os.environ.get("HQA_PREDICTION_DIR", str(REPO_DIR / "predictions"))
)
OPPORTUNITY_DIR = Path(
    os.environ.get("HQA_OPPORTUNITY_DIR", str(REPO_DIR / "opportunities"))
)
MARKET_FORESIGHT_DIR = Path(
    os.environ.get(
        "HQA_MARKET_FORESIGHT_DIR",
        str(REPO_DIR / "market_foresight"),
    )
)
HERMES_ARTIFACT_FEED_PATH = Path(
    os.environ.get(
        "HQA_ARTIFACT_FEED_PATH",
        str(REPO_DIR / "artifacts" / "hermes-feed" / "manifest.v1.json"),
    )
)
AUTOMATION_DIR = Path(
    os.environ.get("HQA_AUTOMATION_DIR", str(REPO_DIR / "automation"))
)
AUTOMATION_RUNS_PATH = AUTOMATION_DIR / "runs.jsonl"
NOTIFICATION_OUTBOX_PATH = Path(
    os.environ.get(
        "HQA_NOTIFICATION_OUTBOX_PATH",
        str(AUTOMATION_DIR / "notification-outbox.jsonl"),
    )
)
FULL9H_PROJECTION_DIR = Path(
    os.environ.get(
        "HQA_FULL9H_PROJECTION_DIR",
        str(REPO_DIR / "artifacts" / "hermes-feed" / "projections"),
    )
)
WEEKLY_REVIEW_PROJECTION_PATH = FULL9H_PROJECTION_DIR / "weekly-review.v1.json"
OPPORTUNITY_SUMMARY_PROJECTION_PATH = (
    FULL9H_PROJECTION_DIR / "opportunity-summary.v1.json"
)
AUTOMATION_STATUS_PROJECTION_PATH = FULL9H_PROJECTION_DIR / "automation-status.v1.json"
FULL9H_NOTIFY_TARGET = os.environ.get("HQA_FULL9H_NOTIFY_TARGET", "local")
OPTIONS_SCAN_DIR = Path(
    os.environ.get(
        "HQA_OPTIONS_SCAN_DIR",
        str(
            REPO_DIR
            / "data"
            / "_runtime"
            / "agent-v02-work"
            / "ai-quant-platform"
            / "data"
            / "options_scans"
        ),
    )
)
RUNTIME_DIR = Path(
    os.environ.get("HQA_RUNTIME_DIR", str(REPO_DIR / "data" / "_runtime"))
)
# V3 authority defaults are canonical repo/device identities, not children of
# the generic HQA_RUNTIME_DIR test seam. The four explicit HQA_* overrides
# below remain available for hermetic direct-CLI tests; installed Hermes
# wrappers overwrite them with these canonical values before Python starts.
CANONICAL_INTENT_PAYLOAD_DIR = REPO_DIR / "data" / "_runtime" / "intent-payloads-v2"
CANONICAL_WORKFLOW_AUTHORITY_DIR = (
    REPO_DIR / "data" / "_runtime" / "workflow-authority-v2"
)
CANONICAL_INTENT_PAYLOAD_CRYPTO_HELPER = (
    Path.home() / ".hermes" / "bin" / "hqa-intent-payload-crypto"
)
CANONICAL_WORKFLOW_OWNER_USER_ID = "local-owner-v1"
INTENT_PAYLOAD_DIR = Path(
    os.environ.get(
        "HQA_INTENT_PAYLOAD_DIR",
        str(CANONICAL_INTENT_PAYLOAD_DIR),
    )
)
WORKFLOW_AUTHORITY_DIR = Path(
    os.environ.get(
        "HQA_WORKFLOW_AUTHORITY_DIR",
        str(CANONICAL_WORKFLOW_AUTHORITY_DIR),
    )
)
INTENT_PAYLOAD_CRYPTO_HELPER = Path(
    os.environ.get(
        "HQA_INTENT_PAYLOAD_CRYPTO_HELPER",
        str(CANONICAL_INTENT_PAYLOAD_CRYPTO_HELPER),
    )
)
WORKFLOW_OWNER_USER_ID = os.environ.get(
    "HQA_WORKFLOW_OWNER_USER_ID", CANONICAL_WORKFLOW_OWNER_USER_ID
)
FACTOR_EXPERIMENT_OUTPUT_DIR = Path(
    os.environ.get(
        "HQA_FACTOR_EXPERIMENT_OUTPUT_DIR",
        str(RUNTIME_DIR / "factor-experiments"),
    )
)
SIGNAL_THRESHOLDS_PATH = Path(
    os.environ.get("HQA_SIGNAL_THRESHOLDS", str(RUNTIME_DIR / "signal_thresholds.json"))
)

# These two admission anchors are intentionally not environment-overridable.
# Tests monkeypatch the module constants directly.
HERMES_GATEWAY_CAPABILITIES_PATH = (
    REPO_DIR / "config" / "hermes-gateway-capabilities.v1.json"
)
HERMES_GATEWAY_REVIEW_PATH = (
    REPO_DIR / "config" / "hermes-gateway-capabilities.v1.review.json"
)
HERMES_BIN_PATH = Path(
    os.environ.get("HQA_HERMES_BIN_PATH", "/Users/sunyibo/.local/bin/hermes")
)
HERMES_SOURCE_DIR = Path(
    os.environ.get(
        "HQA_HERMES_SOURCE_DIR",
        "/Users/sunyibo/.hermes/hermes-agent",
    )
)

# Nominal safety baseline. Any deviation from these values is an alert.
EXPECTED_SAFETY = {
    "dry_run": "true",
    "paper_trading": "true",
    "live_trading_enabled": "false",
    "kill_switch": "true",
}

# Bound to platform radar.compute_global_score (clip seller composite to 0–100).
EXPECTED_SCORING_MODEL = "radar.global_score.seller_composite_v1"

# Default Scene-B / research data provider. Matches platform default_data_provider
# (futu). Tiingo requires an explicit opt-in when a token is configured.
DEFAULT_DATA_PROVIDER = os.environ.get("HQA_DEFAULT_DATA_PROVIDER", "futu")


def _optional_finite_float(value: Any) -> Optional[float]:
    if value is None:
        return None
    try:
        parsed = float(value)
    except (TypeError, ValueError):
        return None
    if parsed != parsed or parsed in (float("inf"), float("-inf")):
        return None
    return parsed


def _parse_score_scale(value: Any) -> Optional[tuple[float, float]]:
    if not isinstance(value, (list, tuple)) or len(value) != 2:
        return None
    low = _optional_finite_float(value[0])
    high = _optional_finite_float(value[1])
    if low is None or high is None or high < low:
        return None
    return (low, high)


def _read_threshold_payload(path: Path) -> dict[str, Any]:
    min_score: Optional[float] = None
    min_iv_rank: Optional[float] = None
    source = "none"
    scoring_model: Optional[str] = None
    score_scale: Optional[tuple[float, float]] = None
    if path.exists():
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError, ValueError):
            data = {}
        if isinstance(data, dict):
            parsed_score = _optional_finite_float(data.get("min_score"))
            if parsed_score is not None:
                min_score = parsed_score
                source = "file"
            parsed_iv = _optional_finite_float(data.get("min_iv_rank"))
            if parsed_iv is not None:
                min_iv_rank = parsed_iv
                source = "file" if source == "none" else source
            raw_model = data.get("scoring_model")
            if isinstance(raw_model, str) and raw_model.strip():
                scoring_model = raw_model.strip()
            score_scale = _parse_score_scale(data.get("score_scale"))
    return {
        "min_score": min_score,
        "min_iv_rank": min_iv_rank,
        "source": source,
        "scoring_model": scoring_model,
        "score_scale": score_scale,
    }


def _apply_threshold_env(payload: dict[str, Any]) -> dict[str, Any]:
    result = dict(payload)
    env_score = os.environ.get("HQA_MIN_SCORE")
    if env_score is not None and env_score.strip() != "":
        parsed_env = _optional_finite_float(env_score)
        if parsed_env is not None:
            result["min_score"] = parsed_env
            result["source"] = "env"
    env_iv = os.environ.get("HQA_MIN_IV_RANK")
    if env_iv is not None and env_iv.strip() != "":
        parsed_env_iv = _optional_finite_float(env_iv)
        if parsed_env_iv is not None:
            result["min_iv_rank"] = parsed_env_iv
            result["source"] = "env" if result["source"] == "none" else result["source"]
    return result


def _finalize_thresholds(payload: dict[str, Any]) -> dict[str, Any]:
    min_score = payload.get("min_score")
    min_iv_rank = payload.get("min_iv_rank")
    scoring_model = payload.get("scoring_model")
    score_scale = payload.get("score_scale")
    refused = False
    refuse_reason: Optional[str] = None
    if scoring_model == EXPECTED_SCORING_MODEL and score_scale is None:
        refused = True
        refuse_reason = "missing_score_scale"
        min_score = None
        min_iv_rank = None
    elif (
        min_score is not None and score_scale is not None and min_score > score_scale[1]
    ):
        refused = True
        refuse_reason = "min_score_above_score_scale"
        min_score = None
        min_iv_rank = None
    return {
        "min_score": min_score,
        "min_iv_rank": min_iv_rank,
        "source": payload.get("source") or "none",
        "scoring_model": scoring_model,
        "score_scale": score_scale,
        "refused": refused,
        "refuse_reason": refuse_reason,
    }


def load_signal_thresholds(path: Optional[Path] = None) -> dict[str, Any]:
    """Load Scene-A alert thresholds.

    Returns min_score / min_iv_rank / source plus optional scoring_model,
    score_scale, refused, refuse_reason. Missing / invalid file → both
    thresholds None (collect mode, D-15). Env overrides: ``HQA_MIN_SCORE``,
    ``HQA_MIN_IV_RANK`` (when set) win over the numeric file values.
    A min_score above the declared score_scale high bound is refused so a
    0–100 model cannot keep a leftover 150 and stay silently dark.
    """
    payload = _apply_threshold_env(
        _read_threshold_payload(path or SIGNAL_THRESHOLDS_PATH)
    )
    return _finalize_thresholds(payload)


def resolve_signal_thresholds(
    path: Optional[Path] = None,
    *,
    min_score: Optional[float] = None,
    min_iv_rank: Optional[float] = None,
) -> dict[str, Any]:
    """Load file+env thresholds, then apply CLI numeric overrides and re-gate."""
    payload = _apply_threshold_env(
        _read_threshold_payload(path or SIGNAL_THRESHOLDS_PATH)
    )
    if min_score is not None:
        payload["min_score"] = min_score
        payload["source"] = "cli"
    if min_iv_rank is not None:
        payload["min_iv_rank"] = min_iv_rank
        payload["source"] = "cli"
    return _finalize_thresholds(payload)
