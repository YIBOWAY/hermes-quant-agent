from __future__ import annotations

import importlib
import json
import os
from pathlib import Path

import hqa.config as config


def test_repo_and_platform_paths():
    # A controlled Git worktree has a different directory basename by design;
    # bind the runtime root to the imported package instead of one checkout name.
    assert config.REPO_DIR == Path(config.__file__).resolve().parent.parent
    assert (config.REPO_DIR / "hqa").is_dir()
    assert (config.REPO_DIR / "pyproject.toml").is_file()
    assert config.AIQP_DIR == Path(
        os.environ.get("HQA_AIQP_DIR", "/Users/sunyibo/programs/ai-quant-platform")
    )
    assert (
        config.QUANT_SYSTEM_BIN == config.AIQP_DIR / "ai-quant" / "bin" / "quant-system"
    )
    assert config.LOG_DIR == config.REPO_DIR / "logs"
    assert config.PREDICTION_DIR == config.REPO_DIR / "predictions"
    assert config.OPPORTUNITY_DIR == config.REPO_DIR / "opportunities"
    assert config.MARKET_FORESIGHT_DIR == config.REPO_DIR / "market_foresight"
    assert (
        config.HERMES_ARTIFACT_FEED_PATH
        == config.REPO_DIR / "artifacts" / "hermes-feed" / "manifest.v1.json"
    )
    assert config.OPTIONS_SCAN_DIR == (
        config.REPO_DIR
        / "data"
        / "_runtime"
        / "agent-v02-work"
        / "ai-quant-platform"
        / "data"
        / "options_scans"
    )
    assert (
        config.CANONICAL_INTENT_PAYLOAD_DIR
        == config.REPO_DIR / "data" / "_runtime" / "intent-payloads-v2"
    )
    assert (
        config.CANONICAL_WORKFLOW_AUTHORITY_DIR
        == config.REPO_DIR / "data" / "_runtime" / "workflow-authority-v2"
    )
    assert config.CANONICAL_WORKFLOW_OWNER_USER_ID == "local-owner-v1"


def test_generic_runtime_override_does_not_redirect_v3_canonical_roots(
    monkeypatch, tmp_path
) -> None:
    monkeypatch.setenv("HQA_RUNTIME_DIR", str(tmp_path / "escaped-runtime"))
    try:
        importlib.reload(config)
        assert config.RUNTIME_DIR == tmp_path / "escaped-runtime"
        assert config.INTENT_PAYLOAD_DIR == config.CANONICAL_INTENT_PAYLOAD_DIR
        assert config.WORKFLOW_AUTHORITY_DIR == config.CANONICAL_WORKFLOW_AUTHORITY_DIR
    finally:
        monkeypatch.undo()
        importlib.reload(config)


def test_expected_safety_baseline():
    assert config.EXPECTED_SAFETY == {
        "dry_run": "true",
        "paper_trading": "true",
        "live_trading_enabled": "false",
        "kill_switch": "true",
    }


def test_log_dir_env_override(monkeypatch, tmp_path):
    monkeypatch.setenv("HQA_LOG_DIR", str(tmp_path / "mylogs"))
    try:
        importlib.reload(config)
        assert config.LOG_DIR == tmp_path / "mylogs"
    finally:
        monkeypatch.undo()
        importlib.reload(config)


def test_prediction_dir_env_override(monkeypatch, tmp_path):
    monkeypatch.setenv("HQA_PREDICTION_DIR", str(tmp_path / "predictions"))
    try:
        importlib.reload(config)
        assert config.PREDICTION_DIR == tmp_path / "predictions"
    finally:
        monkeypatch.undo()
        importlib.reload(config)


def test_opportunity_dir_env_override(monkeypatch, tmp_path):
    monkeypatch.setenv("HQA_OPPORTUNITY_DIR", str(tmp_path / "opportunities"))
    try:
        importlib.reload(config)
        assert config.OPPORTUNITY_DIR == tmp_path / "opportunities"
    finally:
        monkeypatch.undo()
        importlib.reload(config)


def test_artifact_paths_env_override(monkeypatch, tmp_path):
    monkeypatch.setenv("HQA_MARKET_FORESIGHT_DIR", str(tmp_path / "foresight"))
    monkeypatch.setenv("HQA_ARTIFACT_FEED_PATH", str(tmp_path / "feed.json"))
    try:
        importlib.reload(config)
        assert config.MARKET_FORESIGHT_DIR == tmp_path / "foresight"
        assert config.HERMES_ARTIFACT_FEED_PATH == tmp_path / "feed.json"
    finally:
        monkeypatch.undo()
        importlib.reload(config)


def test_default_data_provider_is_futu():
    assert config.DEFAULT_DATA_PROVIDER == "futu"


def test_load_signal_thresholds_missing_file_is_collect(tmp_path):
    result = config.load_signal_thresholds(tmp_path / "missing.json")
    assert result["min_score"] is None
    assert result["min_iv_rank"] is None
    assert result["source"] == "none"


def test_load_signal_thresholds_from_file(tmp_path):
    path = tmp_path / "signal_thresholds.json"
    path.write_text(
        json.dumps({"min_score": 150, "min_iv_rank": None}), encoding="utf-8"
    )
    result = config.load_signal_thresholds(path)
    assert result["min_score"] == 150.0
    assert result["min_iv_rank"] is None
    assert result["source"] == "file"


def test_load_signal_thresholds_env_overrides_file(tmp_path, monkeypatch):
    path = tmp_path / "signal_thresholds.json"
    path.write_text(json.dumps({"min_score": 150}), encoding="utf-8")
    monkeypatch.setenv("HQA_MIN_SCORE", "140")
    try:
        result = config.load_signal_thresholds(path)
        assert result["min_score"] == 140.0
        assert result["source"] == "env"
    finally:
        monkeypatch.delenv("HQA_MIN_SCORE", raising=False)


def test_committed_signal_thresholds_are_bound_to_zero_hundred_score_model():
    path = config.REPO_DIR / "data" / "_runtime" / "signal_thresholds.json"
    raw = json.loads(path.read_text(encoding="utf-8"))
    assert raw["scoring_model"] == config.EXPECTED_SCORING_MODEL
    assert raw["score_scale"] == [0, 100]
    assert raw["min_score"] == 71
    assert raw["min_iv_rank"] is None

    loaded = config.load_signal_thresholds(path)
    assert loaded["min_score"] == 71.0
    assert loaded["min_iv_rank"] is None
    assert loaded["scoring_model"] == config.EXPECTED_SCORING_MODEL
    assert loaded["score_scale"] == (0.0, 100.0)
    assert loaded["refused"] is False


def test_load_signal_thresholds_refuses_min_score_above_declared_scale(tmp_path):
    path = tmp_path / "signal_thresholds.json"
    path.write_text(
        json.dumps(
            {
                "min_score": 150,
                "min_iv_rank": None,
                "scoring_model": config.EXPECTED_SCORING_MODEL,
                "score_scale": [0, 100],
            }
        ),
        encoding="utf-8",
    )
    result = config.load_signal_thresholds(path)
    assert result["min_score"] is None
    assert result["min_iv_rank"] is None
    assert result["refused"] is True
    assert result["refuse_reason"] == "min_score_above_score_scale"
    assert result["scoring_model"] == config.EXPECTED_SCORING_MODEL
    assert result["score_scale"] == (0.0, 100.0)


def test_resolve_signal_thresholds_cli_min_score_must_pass_scale_gate(tmp_path):
    path = tmp_path / "signal_thresholds.json"
    path.write_text(
        json.dumps(
            {
                "min_score": 71,
                "min_iv_rank": None,
                "scoring_model": config.EXPECTED_SCORING_MODEL,
                "score_scale": [0, 100],
            }
        ),
        encoding="utf-8",
    )
    refused = config.resolve_signal_thresholds(path, min_score=150.0)
    assert refused["refused"] is True
    assert refused["refuse_reason"] == "min_score_above_score_scale"
    assert refused["min_score"] is None

    accepted = config.resolve_signal_thresholds(path, min_score=71.0)
    assert accepted["refused"] is False
    assert accepted["min_score"] == 71.0


def test_load_signal_thresholds_refuses_expected_model_without_score_scale(tmp_path):
    path = tmp_path / "signal_thresholds.json"
    path.write_text(
        json.dumps(
            {
                "min_score": 71,
                "scoring_model": config.EXPECTED_SCORING_MODEL,
            }
        ),
        encoding="utf-8",
    )
    result = config.load_signal_thresholds(path)
    assert result["refused"] is True
    assert result["refuse_reason"] == "missing_score_scale"
    assert result["min_score"] is None
