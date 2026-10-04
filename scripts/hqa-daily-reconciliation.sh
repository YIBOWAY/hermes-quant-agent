#!/bin/bash
# Daily read-only sync-report snapshot for cloud reconciliation. Never reconciles anything.
set +x
set -euo pipefail
umask 077

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
INTAKE="$HOME/.hermes/scripts/hqa-research-intake.sh"
RECEIPTS_DIR="$REPO_ROOT/output/grok-bot-team/receipts"
TODAY="$(date +%F)"

fail() {
  echo "hqa-daily-reconciliation: $1" >&2
  exit 1
}
[[ -x "$INTAKE" ]] || fail "intake_script_missing:$INTAKE"
mkdir -p "$RECEIPTS_DIR"
PYTHON="$(command -v python3 || true)"
[[ -n "$PYTHON" ]] || PYTHON="/usr/bin/python3"
[[ -x "$PYTHON" ]] || fail "python3_missing"

TMP="$(mktemp "$RECEIPTS_DIR/.sync-report-XXXXXX")"
trap 'rm -f "$TMP"' EXIT
"$INTAKE" sync-report >"$TMP" || fail "sync_report_failed"
"$PYTHON" - "$TMP" <<'PY' || fail "sync_report_not_ok"
import json, sys
d = json.load(open(sys.argv[1]))
raise SystemExit(0 if d.get("ok") is True else 1)
PY

DEST="$("$PYTHON" - "$TMP" "$RECEIPTS_DIR" "$TODAY" <<'PY'
import itertools, os, pathlib, sys
source, directory, day = sys.argv[1:]
# The temporary file is complete and on the same filesystem. link() publishes
# it atomically and refuses an existing name, even across concurrent callers.
for suffix in itertools.count():
    name = f"sync-report-{day}" + (f"-{suffix}" if suffix else "") + ".json"
    destination = pathlib.Path(directory) / name
    try:
        os.link(source, destination)
    except FileExistsError:
        continue
    print(destination)
    break
PY
)"
rm -f "$TMP"
trap - EXIT

"$PYTHON" - "$DEST" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
counts = d.get("counts_by_outcome") or {}
cbo = ",".join(f"{k}={v}" for k, v in sorted(counts.items()))
print(
    "sync-report {date} total_jobs={total} counts_by_outcome={{{cbo}}}"
    " content_sha256={sha} latest_job_updated_at={latest}".format(
        date=d.get("generated_at", "?"),
        total=d.get("total_jobs", "?"),
        cbo=cbo,
        sha=d.get("content_sha256", "?"),
        latest=d.get("latest_job_updated_at", "?"),
    )
)
PY
