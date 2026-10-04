#!/bin/bash
# HQA options scan collection (real Futu chains; requires OpenD running).
# The platform-dir placeholder is replaced by install.sh at deploy time.
set -euo pipefail
unset PYTHONPATH PYTHONHOME
# Nightly Futu artifacts must land on the deploy-mirror data root that live
# :8765 / :3001 read. The development main checkout is not that tree.
RUNTIME_PLATFORM="__HQA_PLATFORM_DIR__"
cd "$RUNTIME_PLATFORM"

WEEKDAY="$(TZ=Asia/Shanghai date +%u)"
CURATED_UNIVERSE="$RUNTIME_PLATFORM/data/options_universe/curated_wheel.csv"
WIDE_UNIVERSE="$RUNTIME_PLATFORM/data/options_universe/sp500_nasdaq100.csv"

case "$WEEKDAY" in
  1|2|3|4|5)
    exec "$RUNTIME_PLATFORM/ai-quant/bin/quant-system" \
      options daily-task \
      --provider futu \
      --top 34 \
      --universe-source existing \
      --universe-path "$CURATED_UNIVERSE" \
      --output-dir "$RUNTIME_PLATFORM/data/options_scans"
    ;;
  6)
    "$RUNTIME_PLATFORM/ai-quant/bin/quant-system" \
      options daily-task \
      --provider futu \
      --top 34 \
      --universe-source existing \
      --universe-path "$CURATED_UNIVERSE" \
      --output-dir "$RUNTIME_PLATFORM/data/options_scans"
    # Sequential 34 + 100 stays within the existing 7200-second cron timeout.
    exec "$RUNTIME_PLATFORM/ai-quant/bin/quant-system" \
      options daily-task \
      --provider futu \
      --top 100 \
      --universe-source public \
      --universe-path "$WIDE_UNIVERSE" \
      --iv-history-dir "$RUNTIME_PLATFORM/data/options_scans/iv_history" \
      --output-dir "$RUNTIME_PLATFORM/data/options_scans/wide"
    ;;
  *)
    echo "hqa-options-collect: unsupported Asia/Shanghai weekday $WEEKDAY" >&2
    exit 2
    ;;
esac
