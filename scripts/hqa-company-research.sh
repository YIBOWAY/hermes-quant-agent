#!/bin/bash
# Bounded company evidence tools; deliberately no broker/account/order command.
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
  printf '{"contract":"hqa.company_research/v1","ok":false,"status":"failed","error":"%s"}\n' "$1"
  exit 78
}
case "${1:-}" in
  show|section|refresh|compare|sources|check-sources|--help|-h) ;;
  *) fail "company_cli_arguments_invalid" ;;
esac
[[ "$PLATFORM_DIR" == /* && -f "$PLATFORM_DIR/src/quant_system/research/company_research_cli.py" ]] || fail "company_module_missing"
[[ -f "$ENV_FILE" && ! -L "$ENV_FILE" ]] || fail "company_env_invalid"
if [[ "$(uname -s)" == Darwin ]]; then
  metadata="$(stat -f '%u %Lp' "$ENV_FILE")"
else
  metadata="$(stat -c '%u %a' "$ENV_FILE")"
fi
read -r env_owner env_mode <<<"$metadata"
[[ "$env_owner" == "$(id -u)" && "$env_mode" =~ ^0?600$ ]] || fail "company_env_owner_or_mode_invalid"
set -a
source "$ENV_FILE"
set +a
set +x
export QS_DATABASE_AUTO_MIGRATE=false
PYTHON="${QS_D34_WORKER_PYTHON:-${QS_QUANT_BACKEND_PYTHON:-$PLATFORM_DIR/.venv/bin/python}}"
[[ -x "$PYTHON" ]] || fail "company_python_missing"
"$PYTHON" -I -B -c 'import sys; raise SystemExit(0 if sys.version_info[:2] == (3,11) else 1)' >/dev/null 2>&1 || fail "company_python_must_be_3_11"
unset PYTHONPATH PYTHONHOME PYTHONSTARTUP PYTHONINSPECT
export PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH="$PLATFORM_DIR/src"
export PATH="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"
cd "$PLATFORM_DIR"
exec "$PYTHON" -m quant_system.research.company_research_cli "$@"
