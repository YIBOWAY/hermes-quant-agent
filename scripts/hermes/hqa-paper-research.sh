#!/bin/bash
# Local paper-only research coordinators; stdin may carry one strict managed
# material body, while argv, environment, and stdout remain body-free.
set -euo pipefail

case "${1:-}" in
  verify-from-registered)
    if [ "$#" -ne 3 ] || [[ -z "$2" || -z "$3" ]]; then
      printf '%s\n' 'registered_factor_verify_error=expected_factor_id_and_ordered_universe' >&2
      exit 2
    fi
    ;;
  chat-research)
    ;;
  *)
    printf '%s\n' '{"contract":"agent-v0.2-paper-research-cli/v1","operation":"invalid","ok":false,"error":{"code":"paper_research_invalid_arguments","message":"paper research operation is invalid","retryable":false}}'
    exit 2
    ;;
esac

export HQA_AIQP_DIR="__HQA_PLATFORM_DIR__"
export HQA_QUANT_SYSTEM_BIN="__HQA_PLATFORM_DIR__/ai-quant/bin/quant-system"
unset PYTHONPATH PYTHONHOME PYTHONSTARTUP PYTHONINSPECT PYTHONUSERBASE
export PYTHONNOUSERSITE=1
if [ "$1" = "chat-research" ]; then
  exec "__HERMES_SCRIPTS_DIR__/hqa-platform-runtime.py" chat-research
fi
if [ "$1" = "verify-from-registered" ]; then
  exec "__HERMES_SCRIPTS_DIR__/hqa-platform-runtime.py" \
    verify-from-registered "$2" "$3"
fi
printf '%s\n' '{"contract":"agent-v0.2-paper-research-cli/v1","operation":"invalid","ok":false,"error":{"code":"paper_research_invalid_arguments","message":"paper research operation is invalid","retryable":false}}'
exit 2
