# Hermes-quant-agent

> **公开快照（2026-10-04）**：本仓库同步产品源码、测试和公开派生文档；私人会话、账户明细及原始运行证据保留在本地，历史失败与 PARTIAL 结论不变。见[发布范围说明](docs/publication-20261004.md)。

Hermes orchestration layer for the local `ai-quant-platform`. Together they are
one personal quant assistant: watch the book, reproduce a factor, backtest,
run registered strategies on paper every day, and show honest results.

The only current plan is
[`docs/plans/2026-09-14-alpha-research-reset.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/plans/2026-09-14-alpha-research-reset.md)
(v3.2, Phase 2 implementation authorized on 2026-09-20).
`D-32` / `D-33` / `D-34` are leftover code names, not product lines.
Automated paper stops at paper; live qualification stays human.

Current implementation, real-data validation, and deployed adoption are tracked
separately in the [Phase 2 receipt](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-09-20-phase2-implementation.md).
The earlier OP plan and its SEALED/PASS terminology remain historical evidence,
not the current work queue. Re-read Git for mutable source and deployment-mirror
HEADs. Migration 034 was applied exactly once.
Runtime readiness is mutable: re-run the local status commands below instead of
treating a dated health observation as a standing fact. Public/release/live
authorization remains outside this local paper-only product contract.

## Normal local operation

The Mac runtime is persistent and project-owned: Docker PostgreSQL plus Hermes,
Platform backend/frontend and the HQA connector run under user LaunchAgents.
Start or inspect the existing runtime from the Platform runtime checkout:

```bash
cd ${HOME}/programs/Hermes-quant-agent/data/_runtime/agent-v02-work/ai-quant-platform
bash scripts/local_mac_stack.sh start
bash scripts/local_mac_stack.sh status
```

Use only `~/.hermes/scripts/hqa-hermes-update.sh check|apply` for controlled
Hermes updates. Local trust simplifies the single-user identity ceremony; it
does not relax paper limits, migrations, live gates, the kill switch, or public
release controls.

Start with [`docs/README.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/README.md). Historical Phase, Wave, D-xx and
V0–V8 documents remain delivery evidence, not the current operations queue.

- **Safety watchdog** (`hqa.doctor_watchdog`) — `[SILENT]`; JSON-first safety
  parse; splits `[INFRA]` (doctor/platform failure) vs `[SAFETY]` (baseline
  breach) so infra flaps no longer masquerade as kill-switch failures.
- **Pre-market digest** (`hqa.premarket_digest`) — daily summary of platform
  safety status, the latest collected Futu options-radar artifact, and AI HOT
  headlines with explicit degraded labels when sources are unavailable.
- **Review log** (`hqa.reviewlog`, `hqa.review_cli`) — append-only JSONL
  cognition store with Markdown rendering and human-filled confirmation fields.
- **Signal watchdog** (`hqa.signal_watchdog`) — consumes collected scan
  artifacts; loads `data/_runtime/signal_thresholds.json` (`min_score`, optional
  `min_iv_rank`) to exit permanent collect. Missing artifact sets
  `artifact_missing=true` in the log. Does not launch expensive Futu scans or
  `factor refresh-lab` by default (`--scan` / `--refresh-lab` opt-in).
- **Opportunity ledger** (`hqa.opportunities`, `hqa.opportunity_cli`) — folds
  structured `signal_records` into a locked append-only decision/action ledger.
  It validates exact platform signal/execution IDs through the pure
  `paper strategies observations` seam and records complete coverage watermarks
  before an eligible, expired action window can become `missed`. Current
  options-scan candidates remain `not_actionable` because the platform has no
  supported paper-options execution route. Use `hqa-opportunities.sh
  sync-signals|decide|record-action|sync-actions|reconcile|list`; symbol matching
  is forbidden and no command creates a signal, execution or trade.
- **Weekly review** (`hqa.weekly_review`) — emits a strict seven-day aggregate
  across safety, signals, reviews, prediction calibration and opportunity state;
  malformed sources degrade locally instead of breaking the whole projection.
- **Same-chat research + registered-factor verification** — managed structured
  output extracts note/formula/ordered universe. `chat-research` handles the
  sole natural-language product path and stops at verified. An explicit
  `verify-from-registered` command binds an exact registered-factor source
  adapter, generates canonical current-session Qlib and Platform receipts, then
  revalidates comparison, DSR, hung correlation and cost before the same
  candidate-book write; it never hangs or touches an account.
- **Options recommendations** — HQA owns the installed Hermes cron job
  `hqa-options-collect` (`0 22 * * 1-6`, Asia/Shanghai). The Platform page can
  start the same fixed Futu/34-ticker background task immediately; HQA's
  summary and opportunity consumers remain read-only. See the
  [operations runbook](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/runbooks/options-recommendations.md).
- **Portfolio risk v2** (`hqa.portfolio_risk`) — consumes the unified paper
  snapshot once, writes one finite `logs/portfolio_risk.jsonl` artifact, and
  reports current long/short/gross/net exposure, gross-book concentration,
  account weights, valuation provenance, and repository degradation. Invested
  accounts also request strict Futu QFQ daily history through the platform
  `data prices` seam, globally align trading dates before returns, and report
  per-position beta versus SPY plus position-pair correlations. History failure
  degrades only that section and preserves current facts. It does not substitute
  sample/local/Tiingo/Longbridge data or calculate aggregate beta, VaR, FX,
  threshold verdicts, forecasts, or trading actions.
- **Prediction ledger** (`hqa.predictions`, `hqa.prediction_cli`) — records an
  explicitly stated US-equity direction forecast as a locked append-only JSONL
  event, anchors it to the latest completed Futu/QFQ session, and later scores
  the first actual session on or after the calendar horizon. Create and score
  are idempotent; concurrent IDs/scores use a local POSIX lock and CAS; torn or
  corrupt ledgers fail closed. The score is a declared-direction binary Brier,
  not a three-class probability score. There is no sample/local/Tiingo/
  Longbridge fallback and no account, strategy, backtest, or trading side
  effect. Use `hqa-prediction.sh create|list|reconcile`; full 9H now runs a
  bounded post-close reconcile but never creates predictions. Runtime data
  defaults to `predictions/`; override it with
  `HQA_PREDICTION_DIR` or `--prediction-dir` (use a temporary override for
  smoke tests rather than fabricating a formal prediction).
- **Market foresight** (`hqa.market_foresight`,
  `hqa.market_foresight_cli`) — validates a Hermes/user-authored US-equity
  thesis against the latest completed Futu/QFQ session and publishes an
  immutable proposal-only candidate. It never auto-creates a prediction or
  trading action. Use `hqa-market-foresight.sh propose|list`; changed intent
  under the same request ID fails closed.
- **Hermes artifact feed** (`hqa.hermes_artifacts`,
  `hqa.hermes_artifacts_cli`) — rebuilds or reads
  `artifacts/hermes-feed/manifest.v1.json`. Schema 1.1 adds weekly review,
  opportunity summary and per-job automation freshness to the original risk,
  prediction and market-foresight sources. The platform consumes it through the
  same read-only API; use `hqa-artifacts.sh refresh|show`.
- **Full 9H automation** (`hqa.research_automation`) — runs post-close,
  two-hour freshness, Sunday weekly and 15-minute notification-drain jobs through
  Hermes no-agent cron. Stable receipts, a non-blocking process lock and a
  private outbox make replays auditable. The default notification target is
  local; external delivery is not exercised by acceptance. No job generates a
  strategy, runs a backtest, mutates paper state, creates an execution or trades.

- **AI-HOT alerts** (`hqa.aihot_alerts`) — `[SILENT]` notable-news watchdog;
  prints only when score/category filters find something worth attention.

Slice 9G remains the decision/action fact source; full 9H only schedules its safe
read/reconcile interfaces and publishes aggregates. It adds no database table,
POST route, platform scheduler, execution path or trading permission.

Hermes-facing affordances (D-25): read-only platform queries run through
`scripts/hermes/hqa-quant-readonly.sh` (allowlist-gated; **no** full options
scan — the user starts that write from the Platform page, or the installed
22:00 schedule starts it); `hqa-notify.sh` pushes
async completions to Discord with a local JSONL fallback; the `hqa-quant`
skill card gives Hermes artifact-first command templates and a >30s triage
convention. Machine-readable paper-account queries use the existing
`paper account-show --format json` command and the platform's unified snapshot
envelope; there is no second account command or JSON shape. After changing
wrappers/skill: `bash scripts/install.sh`. Historical price reads are allowed
only through the exact `data prices` leaf; `data ingest-*` remains refused.

Same-chat research uses `hqa-paper-research.sh chat-research` with one strict
stdin JSON document. Runtime command/session/run selectors cannot be supplied
by the model; missing note, executable formula, or ordered universe returns one
follow-up question without a Platform write. Complete material dispatches one
digest-stable operation and observes only its read-only result projection.
Successful research stops at a verified candidate. Entering paper trading is a
separate owner/CSRF and source-digest-bound action owned by Platform `/library`;
the coordinator has no hang or trading command.

Ops note (2026-07-09 audit): missing same-day scan meta surfaces as
`DEGRADED: no scan artifact for <date>` in premarket/options-radar digests
rather than silent empty options.

Logic lives in `hqa/` (Python 3.11+, stdlib-only runtime). Hermes cron runs thin wrappers
copied into `~/.hermes/scripts/` by `scripts/install.sh`.

The repository-authoritative published-baseline-to-final upgrade/import/CLI
smoke is:

```bash
upgrade_parent="$(mktemp -d /private/tmp/hqa-noneditable-upgrade.XXXXXX)"
scripts/verify_agent_v02_noneditable_upgrade.sh \
  --output-dir "$upgrade_parent/result"
```

Run it only from the canonical clean release branch after its exact `HEAD` is
published to the `github` remote-tracking ref. The command archives committed
bytes, denies network access, removes provider/trading credentials, keeps the
global kill switch on and live trading off, and writes a private 0700 evidence
root with 0600 command logs and receipt. The published baseline `a5589ba` has a
pytest-only `pyproject.toml`, no PEP 621 project metadata, and no `uv.lock`, so
the command builds a deterministic, explicitly labeled compatibility wheel
around those exact historical `hqa/` bytes. It then consumes the final
`pyproject.toml` and frozen lock offline, upgrades the same copy-based Python
3.11 environment to the final wheel, runs an isolated import and CLI help
smoke, and compares it with an independent fresh-final environment. Source-tree
imports, editable/direct-directory installs, `PYTHONPATH`, `.pth` files,
symlinked identity, URL/branch/commit/tree drift, non-descendant history,
unpublished `HEAD`, and dirty or hidden index state fail closed.

Run the fixed Round 1 Gate 6 focused-safety selector with
`scripts/verify_agent_v02_focused_safety.sh --python ABS --basetemp ABS
--hermes-live ABS --integration-worktree ABS --hermes-python ABS`, using a
release-local Python, a fresh basetemp outside the checkout, and the explicitly
bound owned Hermes root, clean `codex/agent-v0-2-release` integration worktree,
and Hermes Python. The wrapper accepts no other pytest arguments or selectors,
replaces the host environment with disabled-provider and fail-closed trading
rails, and requires private owner-controlled authority paths; only the final
Hermes Python entry may be a checked user-owned symlink.

Separately, build a clean, non-editable full-test environment from the exact current commit
(not from uncommitted working-tree bytes):

```bash
source_checkout="$(pwd -P)"
source_commit="$(git rev-parse HEAD)"
fresh_checkout="$(mktemp -d "$(dirname "$source_checkout")/hqa-committed.XXXXXX")"
git archive --format=tar "$source_commit" | tar -xf - -C "$fresh_checkout"
cd "$fresh_checkout"
env -u PYTHONHOME -u PYTHONPATH uv sync --frozen --extra dev --no-editable --python 3.11
env -u PYTHONHOME -u PYTHONPATH .venv/bin/python -I - <<'PY'
import importlib.metadata as metadata
import os
from pathlib import Path
import hqa

root = Path.cwd().resolve()
package = Path(hqa.__file__).resolve()
distribution = Path(
    metadata.distribution("hermes-quant-agent").locate_file("")
).resolve()
assert os.environ.get("PYTHONPATH") is None
assert root / ".venv" in package.parents
assert root / ".venv" in distribution.parents
print(package)
print(distribution)
PY
test_pycache="$fresh_checkout/.test-pycache"
env -u PYTHONHOME -u PYTHONPATH PYTHONPYCACHEPREFIX="$test_pycache" .venv/bin/python -X int_max_str_digits=0 -I -m pytest --import-mode=importlib
cd "$source_checkout"
rm -R "$fresh_checkout"
```

The committed `uv.lock` is the dependency authority. Runtime dependencies are
empty; the `dev` extra pins the verified test runner exactly. The test-only
`int_max_str_digits=0` setting lets the existing adversarial fixture serialize
its intentional 10,000-digit integer so application-level rejection is still
exercised on Python 3.11. `PYTHONPYCACHEPREFIX` keeps Python 3.11 subprocess
bytecode out of disposable Git fixtures, matching the clean-tree behavior of
the former macOS system-Python runner. Both settings are test-process-only and
are not runtime defaults.

Install/update Hermes script wrappers:

```bash
bash scripts/install.sh
```

Repository recovery packages and detached evidence roots are also repository
tools. Restore receipts intentionally live outside the package they validate,
so each receipt can bind the exact final `recovery-files.json` bytes without a
self-referential or stale pre-receipt digest:

```bash
python -m hqa.repository_recovery_cli capture \
  --repository /absolute/path/to/repository \
  --package /absolute/path/to/evidence/package
python -m hqa.repository_recovery_cli drill \
  --package /absolute/path/to/evidence/package \
  --destination /absolute/path/to/disposable/restore-1 \
  --receipt /absolute/path/to/evidence/receipts/restore-1.json
python -m hqa.repository_recovery_cli verify-receipt \
  --package /absolute/path/to/evidence/package \
  --receipt /absolute/path/to/evidence/receipts/restore-1.json
python -m hqa.repository_recovery_cli build-detached-manifest \
  --root /absolute/path/to/sealed-evidence-tree
python -m hqa.repository_recovery_cli verify-detached-manifest \
  --root /absolute/path/to/sealed-evidence-tree
```

Run two independent `drill` destinations/receipts before relying on a package.
The tools reject existing destinations, symlinks, hard-linked or special
artifacts, path escapes, non-canonical indexes, file-set drift, and digest
changes. A detached `manifest.sha256` covers every other regular file under its
root and never covers itself.

See `docs/README.md` first, then
`docs/design/2026-07-01-roadmap-phases-0b-4.md` for product decisions and
`docs/design/hermes_quant_agent_plan.md` for the original system design.
