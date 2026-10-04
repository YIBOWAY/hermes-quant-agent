#!/usr/bin/env bash
# Owner-run installer for the options-collect LaunchAgent. Its dormant schedule
# mirrors Hermes cron `0 22 * * 1-6`; crontab no longer carries it. Installs
# com.aiquant.options-collect pointing at the installed Hermes wrapper.
# Not referenced by scripts/install.sh: loading stays the owner's action.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LABEL="com.aiquant.options-collect"
DOMAIN="gui/$(id -u)"
TARGET="$HOME/Library/LaunchAgents/$LABEL.plist"
TEMPLATE="$ROOT/scripts/launchd/$LABEL.plist.template"
WRAPPER="$HOME/.hermes/scripts/hqa-options-collect.sh"
LOG_DIR="$ROOT/data/_runtime/agent-v02-work/ai-quant-platform/data/_runtime/logs"
LAUNCHCTL="${QS_LAUNCHCTL_BIN:-/bin/launchctl}"
PLUTIL="${QS_PLUTIL_BIN:-/usr/bin/plutil}"

if [[ ! -x "$WRAPPER" ]]; then
  echo "options_collect_install_error=wrapper_missing:$WRAPPER (run scripts/install.sh first)" >&2
  exit 78
fi
[[ -x "$LAUNCHCTL" && -x "$PLUTIL" && -f "$TEMPLATE" ]] || exit 78
umask 077
mkdir -p "$HOME/Library/LaunchAgents" "$LOG_DIR"
for log in options-collect.launchd.out.log options-collect.launchd.err.log; do
  touch "$LOG_DIR/$log"
  chmod 600 "$LOG_DIR/$log"
done
temporary="$(mktemp "$HOME/Library/LaunchAgents/.${LABEL}.plist.XXXXXX")"
trap 'rm -f "$temporary"' EXIT
escaped_root="${ROOT//\/\\}"
escaped_root="${escaped_root//&/\&}"
escaped_home="${HOME//\/\\}"
escaped_home="${escaped_home//&/\&}"
sed -e "s#__ROOT__#$escaped_root#g" -e "s#__HOME__#$escaped_home#g" "$TEMPLATE" >"$temporary"
"$PLUTIL" -lint "$temporary" >/dev/null
chmod 600 "$temporary"
mv -f "$temporary" "$TARGET"
trap - EXIT
"$LAUNCHCTL" bootout "$DOMAIN/$LABEL" >/dev/null 2>&1 || true
"$LAUNCHCTL" bootstrap "$DOMAIN" "$TARGET"
echo "installed=$TARGET"
