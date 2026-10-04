#!/bin/bash
# Install only the strategy-library skill and wrapper, preserving replaced files.
set -euo pipefail
umask 077

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PLATFORM_DIR="${HQA_AIQP_DIR:-/Users/sunyibo/programs/Hermes-quant-agent/data/_runtime/agent-v02-work/ai-quant-platform}"
HERMES_ROOT="${HERMES_HOME:-$HOME/.hermes}"
SKILL_SOURCE="$REPO_DIR/skills/hermes/hqa-strategy-library/SKILL.md"
WRAPPER_SOURCE="$REPO_DIR/scripts/hqa-strategy-library.sh"
[[ "$#" -eq 0 ]] || { printf 'usage: bash scripts/install_strategy_library.sh\n' >&2; exit 2; }

for checked_path in "$REPO_DIR" "$PLATFORM_DIR" "$HERMES_ROOT"; do
  [[ "$checked_path" =~ ^/[A-Za-z0-9._/@%+=:,-]+$ && "$checked_path" != *"/../"* && "$checked_path" != *"/./"* && "$checked_path" != */.. && "$checked_path" != */. && "$checked_path" != *//* ]] || {
    printf 'strategy installer requires canonical absolute paths\n' >&2; exit 2;
  }
done
[[ -f "$SKILL_SOURCE" && ! -L "$SKILL_SOURCE" && -f "$WRAPPER_SOURCE" && ! -L "$WRAPPER_SOURCE" ]] || {
  printf 'strategy library sources missing or symlinked\n' >&2; exit 2;
}
[[ -f "$PLATFORM_DIR/src/quant_system/research/strategy_library_cli.py" ]] || {
  printf 'strategy library platform module missing\n' >&2; exit 2;
}
for checked_path in "$HERMES_ROOT" "$HERMES_ROOT/scripts" "$HERMES_ROOT/skills" "$HERMES_ROOT/skills/hqa-strategy-library"; do
  [[ ! -L "$checked_path" ]] || { printf 'strategy install target must not be symlinked\n' >&2; exit 2; }
  [[ ! -e "$checked_path" || ( -d "$checked_path" && -O "$checked_path" ) ]] || {
    printf 'strategy install directory must belong to current user\n' >&2; exit 2;
  }
done

STAGING="$(mktemp -d "${TMPDIR:-/tmp}/hqa-strategy-library.XXXXXX")"
PUBLISH_TEMP=""
cleanup() {
  if [[ -n "$PUBLISH_TEMP" ]]; then rm -f "$PUBLISH_TEMP"; fi
  rm -f "$STAGING/wrapper.sh" "$STAGING/SKILL.md"
  rmdir "$STAGING"
}
trap cleanup EXIT
render() {
  sed -e "s|__HQA_PLATFORM_DIR__|$PLATFORM_DIR|g" \
      -e "s|__HQA_REPO_DIR__|$REPO_DIR|g" \
      -e "s|__HERMES_SCRIPTS_DIR__|$HERMES_ROOT/scripts|g" "$1" > "$2"
}
render "$WRAPPER_SOURCE" "$STAGING/wrapper.sh"
render "$SKILL_SOURCE" "$STAGING/SKILL.md"
bash -n "$STAGING/wrapper.sh"
mkdir -p "$HERMES_ROOT/scripts" "$HERMES_ROOT/skills/hqa-strategy-library"
STAMP="$(date -u +%Y%m%dT%H%M%SZ).$$"
publish() {
  local source_file="$1" target_file="$2" file_mode="$3"
  [[ ! -L "$target_file" && ( ! -e "$target_file" || ( -f "$target_file" && -O "$target_file" ) ) ]] || {
    printf 'strategy install file must be regular and current-user owned\n' >&2; exit 2;
  }
  if [[ -f "$target_file" ]] && cmp -s "$source_file" "$target_file"; then
    printf 'unchanged: %s\n' "$target_file"
    return
  fi
  if [[ -f "$target_file" ]]; then
    cp -p "$target_file" "$target_file.bak.$STAMP"
    printf 'backup: %s\n' "$target_file.bak.$STAMP"
  fi
  PUBLISH_TEMP="$(mktemp "$target_file.install.XXXXXX")"
  install -m "$file_mode" "$source_file" "$PUBLISH_TEMP"
  mv "$PUBLISH_TEMP" "$target_file"
  PUBLISH_TEMP=""
  printf 'installed: %s\n' "$target_file"
}
publish "$STAGING/wrapper.sh" "$HERMES_ROOT/scripts/hqa-strategy-library.sh" 700
publish "$STAGING/SKILL.md" "$HERMES_ROOT/skills/hqa-strategy-library/SKILL.md" 600
