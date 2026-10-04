#!/bin/bash
# Installed by install_strategy_library.sh; no scheduler or paper-cycle entry.
set +x
set -euo pipefail
umask 077

DEFAULT_PLATFORM_DIR="__HQA_PLATFORM_DIR__"
if [[ "$DEFAULT_PLATFORM_DIR" == __HQA_* ]]; then
  DEFAULT_PLATFORM_DIR="/Users/sunyibo/programs/Hermes-quant-agent/data/_runtime/agent-v02-work/ai-quant-platform"
fi
PLATFORM_DIR="${HQA_AIQP_DIR:-$DEFAULT_PLATFORM_DIR}"
ENV_FILE="${QS_AGENT_V02_BACKEND_ENV_FILE:-$PLATFORM_DIR/data/_runtime/agent-v0.2-backend.env}"

fail() {
  printf '{"contract":"hqa.strategy_library/v1","ok":false,"status":"error","error":"%s"}\n' "$1"
  exit 78
}

case "${1:-}" in
  list|factor-options|show|import-study|import-backtest|compose|validate|enable|--help|-h) ;;
  *) fail "strategy_cli_arguments_invalid" ;;
esac
[[ "$PLATFORM_DIR" == /* && -d "$PLATFORM_DIR/src/quant_system" ]] || fail "strategy_platform_root_invalid"
[[ -f "$ENV_FILE" && ! -L "$ENV_FILE" ]] || fail "strategy_backend_env_not_regular"
if [[ "$(uname -s)" == "Darwin" ]]; then
  metadata="$(stat -f "%u %Lp" "$ENV_FILE")" || fail "strategy_backend_env_stat_failed"
else
  metadata="$(stat -c "%u %a" "$ENV_FILE")" || fail "strategy_backend_env_stat_failed"
fi
read -r env_owner env_mode <<<"$metadata"
[[ "$env_owner" == "$(id -u)" ]] || fail "strategy_backend_env_wrong_owner"
[[ "$env_mode" =~ ^0?600$ ]] || fail "strategy_backend_env_mode_must_be_600"
set -a
# shellcheck disable=SC1090
source "$ENV_FILE"
set +a
set +x

export QS_DATABASE_AUTO_MIGRATE=false
PYTHON="${QS_D34_WORKER_PYTHON:-${QS_QUANT_BACKEND_PYTHON:-$PLATFORM_DIR/.venv/bin/python}}"
[[ -x "$PYTHON" ]] || fail "strategy_python_not_found"
"$PYTHON" -I -B -c 'import sys; raise SystemExit(0 if sys.version_info[:2] == (3, 11) else 1)' \
  >/dev/null 2>&1 || fail "strategy_python_must_be_3_11"
unset PYTHONPATH PYTHONHOME PYTHONSTARTUP PYTHONINSPECT
export PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH="$PLATFORM_DIR/src"
export PATH="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"
cd "$PLATFORM_DIR"
exec "$PYTHON" -m quant_system.research.strategy_library_cli "$@"
