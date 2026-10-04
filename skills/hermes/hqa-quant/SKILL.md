---
name: hqa-quant
description: "HQA quant ops and paper/literature/factor research (论文、文献、因子与策略研究) from Hermes — current simulated holdings/cash and personalized stock questions, managed same-chat research, read-only market/signal/radar queries, local ledgers, explicit paper actions, artifact-first answers, and scoped long-task completion."
version: 1.22.0
platforms: [macos]
metadata:
  hermes:
    tags: [quant, trading, hqa]
    related_skills: []
---

# HQA Quant Ops

Operate the HQA quant stack (Hermes repo `__HQA_REPO_DIR__` + ai-quant-platform
`__HQA_PLATFORM_DIR__`) with minimum round-trips. Two rules keep latency low and
safety intact:

1. **Answer from artifacts first** — the scheduled watchdogs already wrote the
   answer to a JSONL log. Read it before running anything.
2. **Read-only queries and the exact owner-requested research path need no
   second approval.** Complete managed material may invoke `chat-research`
   once; an explicit owner request may invoke `verify-from-registered` once.
   `verify-from-registered` stops at a verified candidate. New same-chat
   `chat-research` jobs follow the automatic simulated-operation contract below:
   the worker may activate one digest-bound $10,000 sleeve after the existing
   quality/cash checks pass. Neither operation authorizes live trading, manual
   account changes, historical-candidate activation, or a manual paper cycle.
   Historical candidates and explicit activation recovery remain `/library`
   actions; daily signals/fills remain calendar-owned.

### Artifact-first market claims

- Never invent GEX, call/put walls, zero-gamma, FVG, VWAP, PMH/PML, BOS/CHoCH,
  or BUY/SELL composite scores.
- If a number is not in a named local artifact or a read-only wrapper receipt,
  say `unavailable / 不可计算`; never fill it from model memory or Yahoo.
- Do not install or call third-party skills/APIs: quantbuddy.cn, Quiver,
  Indicator MCP, QuantMind, or yfinance-as-authority.
- Opportunity, radar rows, and chart commentary never authorize paper hang,
  live trading, or orders.
- Full options scans remain page/cron-owned. Chat reads artifacts.

### Current-account source precedence

When the user asks about “我的持仓”, “我的资金”, “我的模拟仓”, the current
portfolio, or a stock recommendation personalized to their account, read the
Platform `default` paper account first with the `paper account-show` command
below, or the `quant_account` tool when available. Quote its `base_currency`, cash and positions exactly; unavailable facts
stay unavailable. Do not substitute a broker account, an old artifact, or a
model guess.

Use Longbridge only when the user explicitly asks for Longbridge, 长桥, or the
broker account; then read its account/position data. If both accounts are requested, label
them separately as “平台模拟账户” and “长桥证券账户”; never merge their cash,
positions or currency. For Longbridge assets, label the top-level total with
the response `currency` and each `cash_infos` row with that row's own currency;
never relabel or add unlike currencies.

## Task routing

Use the actual checkout's AGENTS.md and the shared safety rules in §4. Select
only the command and evidence sections needed for the current request; the
command catalog is not a sequential checklist. Explanation or inspection alone
does not authorize research jobs, ledger writes or recovery.

| Request | Read / completion |
|---|---|
| Market, signal, radar or safety question | §2 artifacts, then the exact read-only query in §1 if needed; report provenance or missing evidence |
| A local ledger or existing automation result | Its named ledger/automation subsection in §1; use the reducer and exact receipt |
| A specific supported options observation | Natural-language options research; require the exact contract inputs and return its receipt |
| Current simulated account or personalized holdings | Current-account source precedence, then `paper account-show`; do not substitute broker cash |
| A new same-chat factor job or a registered-factor verification | Same-chat research and automatic simulated operation; these have distinct activation effects |
| A slow authorized operation | §3; return the actual result or documented durable handoff |
| Company fundamentals, financial quality, filings or Longbridge backup capability | Use `hqa-company-research`; its saved snapshot and explicit data refresh are not factor activation |

Keep this file self-contained: the installer currently deploys SKILL.md only.

## 1. Command quick-ref

### Read-only platform queries — no approval needed

Run through the single-command gate wrapper (absolute path, one command, no
`&&`/`|`/`;` so the Hermes `command_allowlist` shortcut applies). The wrapper
re-checks the subcommand against a hardcoded read-only allowlist and refuses
anything else with `REFUSED: not in read-only allowlist` (exit 2).

| Question | Command | Expected output |
|---|---|---|
| Local platform health | `__HERMES_SCRIPTS_DIR__/hqa-quant-readonly.sh doctor` | offline health summary (safety invariants). Prefer the last line of `doctor_watchdog.jsonl` when available. |
| Effective config (secrets masked) | `__HERMES_SCRIPTS_DIR__/hqa-quant-readonly.sh config show` | settings block |
| Strict daily history evidence | `__HERMES_SCRIPTS_DIR__/hqa-quant-readonly.sh data prices --symbol AAPL --symbol SPY --start 2025-06-01 --end 2026-07-10 --provider futu --adjustment qfq --format json` | one multi-symbol Futu/QFQ envelope; no local/sample fallback |
| Registered research factors | `__HERMES_SCRIPTS_DIR__/hqa-quant-readonly.sh factor list` | `factor_id=… name=… version=… lookback=… direction=…` lines |
| Paper account cash/positions | `__HERMES_SCRIPTS_DIR__/hqa-quant-readonly.sh paper account-show --account default --format json` | unified `{account_id, account_exists, account}` snapshot with valuation, price provenance, storage mode, warnings, and reconciliation |
| Official hung / verified / fossils | `__HERMES_SCRIPTS_DIR__/hqa-quant-readonly.sh book` | JSON from `http://127.0.0.1:8765/api/assistant/remote/book`. Answer official hung with `hung_count` (not `verified`). `verified_count` is verified-not-hung. Never treat `paper strategies` or `ops-status` as official hung. Never GET Hermes `:8642` for the book. |

**Book-first for official observation.** If the user asks how many strategies are hung, officially observed, or on the remote book, run the `book` wrapper first and quote `hung_count`. The paper account and sleeve ops-status describe inventory and fossils, not official hung.

The gate forwards trailing flags verbatim (e.g. `paper account-show --account
<main> --format json`). Anything not on the allowlist is refused — including **full options
scans** (`options daily-scan`, `options buyside-screen`, `options daily-task`),
which write snapshots and burn Futu quota. Do not start them from Hermes chat:
read scan results from artifacts (§2); the user may explicitly click the Platform
“立即更新今日推荐” action, and the HQA-owned 22:00 cron runs the same daily task.

### Portfolio risk v2 — no approval needed

Run `__HERMES_SCRIPTS_DIR__/hqa-portfolio-risk.sh --account default` to append
one read-only portfolio-risk artifact and print the human summary generated from
that same artifact. It first consumes the unified **current snapshot** above for
long/short/gross/net exposure, invested-book concentration, account-equity
weights, valuation provenance, and repository evidence. For invested accounts,
v2 then makes one strict `data prices` request for every position plus SPY.

Historical evidence is explicit Futu QFQ daily data only: **no sample, local
cache, Tiingo, or Longbridge substitution**. All symbols are globally aligned by
trading-date inner join before simple close-to-close returns are calculated. At
least **60 aligned returns** are required; that is a data-validity minimum, not a
risk threshold. v2 reports per-position beta vs SPY and position-pair historical
correlation with sample counts. A single position has beta but pair correlation
is not applicable. Provider/sample failure degrades only the history portion;
the current snapshot facts remain visible. Use `--current-only` only when the
user explicitly wants the 9C current-snapshot report without a history request.

This v2 still does **not** calculate VaR, volatility, drawdown, stress, liquidity,
Greeks, FX conversion, forecasts, or projected pending-order exposure. There is
**no risk-policy threshold** configured, so it never invents a breach/safe
verdict. It is an observational report, not trading advice or execution.

### Prediction ledger — local artifact, no trading side effect

Use the deployed JSON-first wrapper; it writes only the HQA-local authoritative
`__HQA_REPO_DIR__/predictions/entries.jsonl` ledger:

| Operation | Command |
|---|---|
| Record an explicit user prediction | `__HERMES_SCRIPTS_DIR__/hqa-prediction.sh create --symbol AAPL --direction up --horizon-date 2026-08-07 --confidence 0.70 --falsifier "the first eligible close is below 300"` |
| Read current states | `__HERMES_SCRIPTS_DIR__/hqa-prediction.sh list --status open` |
| Score one page of due predictions | `__HERMES_SCRIPTS_DIR__/hqa-prediction.sh reconcile --limit 25` |
| Continue a due batch | `__HERMES_SCRIPTS_DIR__/hqa-prediction.sh reconcile --cursor '<next_cursor>' --limit 25` |

`create` and `reconcile` are local artifact writes, but they never modify the
paper account, strategy registry, cache, approval state, or any trading path.
Both consume only strict US-equity Futu/QFQ/1d evidence: **no Longbridge** and
**no sample**, local, Tiingo, or synthetic fallback. The horizon is a calendar
anchor; scoring uses the first actual Futu session `>= horizon_date` and obtains
the entry and outcome prices from the same later QFQ payload.

`confidence` is the probability that the declared direction is correct. The
reported score is a **binary Brier** for that declared-direction event, not a
three-class Brier score. A target range, when supplied, is reported separately
as `range_hit`. Full Slice 9H now performs bounded automatic prediction
reconciliation after the US close; it never creates a prediction automatically.

### Market foresight + Hermes artifact shelf

Use the proposal wrapper only after the user/Hermes research turn has supplied
the thesis. HQA validates strict completed-session Futu/QFQ evidence; it does
not generate a hidden thesis and does not auto-create a prediction:

| Operation | Command |
|---|---|
| Publish a proposal-only candidate | `__HERMES_SCRIPTS_DIR__/hqa-market-foresight.sh propose --symbol AAPL --subject "product validation" --direction flat --horizon-date 2026-07-17 --confidence 0.50 --falsifier "completed close leaves the declared flat band" --rationale "neutral validation baseline; not investment advice" --request-id <stable-id>` |
| List stored candidates | `__HERMES_SCRIPTS_DIR__/hqa-market-foresight.sh list` |
| Rebuild the cross-source feed | `__HERMES_SCRIPTS_DIR__/hqa-artifacts.sh refresh --limit 50` |
| Read the current feed | `__HERMES_SCRIPTS_DIR__/hqa-artifacts.sh show` |

Every candidate is immutable and explicitly `proposal_only`; promotion into the
prediction ledger requires a later human-confirmed `hqa-prediction.sh create`.
The rebuildable feed at
`__HQA_REPO_DIR__/artifacts/hermes-feed/manifest.v1.json` drives the platform's
read-only `/hermes` artifact shelf. A source may be `empty` without making the
whole feed degraded. Feed schema 1.1 has six exact sources: portfolio risk,
prediction, market foresight, weekly review, opportunity summary, and automation
status. Local-trust composer submission is now wired through the managed
conversation/same-chat coordinator; this feed remains a read-only projection
and is not wired to submit a turn or dispatch a task itself. Public composer
and release authorization remain closed.

### Opportunity ledger — evidence only, never execution

Use `__HERMES_SCRIPTS_DIR__/hqa-opportunities.sh` for the 9G
signal/decision/action audit trail. The canonical ledger is
`__HQA_REPO_DIR__/opportunities/entries.jsonl`; always read it through the CLI
so the strict reducer validates identity, event hashes and state transitions.

| Operation | Command |
|---|---|
| Backfill threshold-qualified signals from an existing artifact | `__HERMES_SCRIPTS_DIR__/hqa-opportunities.sh sync-signals --date 2026-07-10` |
| Read folded opportunity states | `__HERMES_SCRIPTS_DIR__/hqa-opportunities.sh list --limit 100` |
| Record a human decision | `__HERMES_SCRIPTS_DIR__/hqa-opportunities.sh decide --signal-id <sig_id> --decision decline --actor human:sunyibo --reason "paper options route unavailable" --request-id <stable-id>` |
| Link an already-existing platform execution by exact IDs | `__HERMES_SCRIPTS_DIR__/hqa-opportunities.sh record-action --signal-id <sig_id> --platform-signal-id <platform_signal_id> --platform-execution-id <execution_id> --actor human:sunyibo` |
| Record a complete platform coverage watermark | `__HERMES_SCRIPTS_DIR__/hqa-opportunities.sh sync-actions --signal-id <sig_id> --covered-through <UTC-Z-timestamp>` |
| Assess due eligible signals | `__HERMES_SCRIPTS_DIR__/hqa-opportunities.sh reconcile --limit 50` |

`sync-signals` consumes an existing scan file and never starts a scan.
`record-action` and `sync-actions` call only the bounded, pure
`paper strategies observations` read seam. They do not use the broad
`paper strategies` allowlist prefix and never invoke generate-signal,
create-execution, execute-pending or recovery. Action linking is exact
`signal_id`/`execution_id`; a matching ticker is not causality.

Current Scene-A rows are option contracts, while resident paper sleeves execute
equity strategies. Because no supported paper-options route exists, real
options rows are `not_actionable` (or `unknown` when identity is incomplete)
and cannot become missed. A `missed` assessment requires explicit eligible
route/deadline, complete untruncated coverage through that deadline, and no
timely linked action or decline. It means an action-window miss only—not missed
profit and not advice to trade. Full Slice 9H aggregates these folded states;
it still never infers causality from a ticker or creates a decision/action.

### Full Slice 9H automation — read-only/proposal-only

The four installed no-agent wrappers are the only automation entry points:

| Job | Wrapper | Asia/Shanghai schedule |
|---|---|---|
| Post-close reconcile | `__HERMES_SCRIPTS_DIR__/hqa-full-9h-daily-close.sh` | `15,25 8 * * 2-6` |
| Freshness projection | `__HERMES_SCRIPTS_DIR__/hqa-full-9h-freshness.sh` | `17 */2 * * *` |
| Weekly review | `__HERMES_SCRIPTS_DIR__/hqa-full-9h-weekly.sh` | `0,10 9 * * 0` |
| Notification drain | `__HERMES_SCRIPTS_DIR__/hqa-full-9h-notification-drain.sh` | `7,22,37,52 * * * *` |

Hermes cron registers them with `--no-agent --deliver local` and deliberately
omits `--workdir`; each wrapper changes to the repository itself, while omitting
workdir keeps long legacy collection jobs from serially blocking full 9H.
The second daily/weekly minute is an idempotent retry of the same logical slot;
drain is offset so it does not collide with either source job's start minute.
Each drain processes at most five remote records, bounding its send portion to
75 seconds even when every remote attempt reaches the timeout.

`daily_close` consumes the latest existing scan without launching one, writes
portfolio risk, performs bounded prediction reconciliation, reads platform
coverage only for source-established eligible opportunities, reconciles missed
states, and rebuilds the feed. `freshness` and `weekly` read local receipts and
folded ledgers. `notification_drain` handles only durable outbox records.

The default target is `local`: one private idempotent receipt is written and no
external message is sent. A configured `discord:<channel>` uses bounded async
delivery. Known failures retain a local fallback; ambiguous timeout/crash state
is `delivery_unknown` and is never automatically retried. These jobs never
generate a strategy, run a backtest, mutate a paper account, create an
execution, send an order, or trade.

### Managed research and explicit paper actions

Run from the repo dir. The user's complete research request is the authority
for the exact `chat-research` operation; do not add a second approval prompt or
old Gate. Likewise, an explicit `verify-from-registered` request authorizes only
that exact content-addressed receipt. Neither command is a general write grant.

#### Natural-language options research (Agent v0.2 Vertical A)

When the user asks in the active `/hermes` managed Session for one specific
put-option observation, invoke:

`__HERMES_SCRIPTS_DIR__/hqa-options-research.sh`

Send exactly one JSON object on stdin:
`{ticker, expiry, strike, goal_note}`. `expiry` is `YYYY-MM-DD`; `strike` is a
positive number. If ticker, expiry, or strike is absent, ask the user for the
missing value instead of guessing it, scanning a chain, or substituting a
different contract. Never call the browser-only `vertical.options_a.bind`
endpoint or type a provider receipt yourself.

This wrapper is the sole natural-language Vertical-A ingress. The Platform
derives a caller-stable action ID from the exact current
`HERMES_PLATFORM_COMMAND_ID`, `HERMES_PLATFORM_SESSION_ID`,
`HERMES_PLATFORM_RUN_ID`, `HERMES_PLATFORM_MANAGED_SESSION_ID`, and normalized
request. It persists the request before provider I/O, binds the exact delivered
conversation Run, grants one Futu read-only call, returns a typed options result,
and seals any uncertain post-claim outcome without automatic replay. A retry of
the same Run and body returns the same completed result. It must never create an
order: `kill_switch=true`, `live_trading_enabled=false`, pending-order processing
OFF, and canonical begin/end zero-order evidence remain mandatory.

The success receipt has contract `agent-v0.2-options-research/v1` and includes
`domain_request_id`, `result_id`, `provider_receipt_id`, `capture_digest`,
`ingress_command_id`, exact Session/Run refs, and `status:"completed"`. Preserve
those references; do not claim success from prose alone.

#### Same-chat research and automatic simulated operation

For a direct factor or strategy research request, use Hermes managed structured
output to extract the research note, executable formula or deterministic rule,
and explicit ordered universe. For a paper or video URL, first read the actual
source with the available extraction tools; a URL by itself is not a formula.
Translate supported daily OHLCV rules into a Qlib expression for `formula`:
fields $close/$open/$high/$low/$volume; Ref, Mean, Std, Sum, Max, Min, Delta,
EMA, Rank, Abs, Log, Sign and + - * /; integer windows 1..252.
Rank is a rolling time-series percentile, not a cross-sectional rank.
The current portfolio uses the highest-scoring symbol (top_k=1), next-session
open execution and roughly three years of daily history. If a strategy needs
different portfolio construction, intraday/options execution, unsupported data,
or an expression that cannot preserve its meaning, explain that limit in this
chat and ask only for the unresolved rules; never replace the source strategy
with a convenient momentum factor.

When the official runtime exposes `quant_research`, call that tool with only
`note`, `formula`, and the ordered `universe`. It obtains the actual session
from Hermes and the confirmed Run/command binding from the project journal;
never supply, invent, or recover those identifiers from prompt text. Missing
material stays missing. A binding error is a real failed submission, not a
reason to fall back to a terminal command or claim a queued job.

Only on the legacy runtime without this plugin, invoke
`__HERMES_SCRIPTS_DIR__/hqa-paper-research.sh chat-research` in the same managed
Hermes Run. Send exactly one strict `hqa.chat_research_material/v1` JSON object
on stdin with fields `contract`, `status`, `note`, `formula`, `universe`, and
`missing_fields`. `status` is only `needs_input` or `material_ready`. Runtime
command/session/Run selectors are injected by the wrapper and are forbidden in
the model output; never copy or infer them from prompt text.

The coordinator trims the note, formula, and individual symbols but must
preserve the ordered universe. It hashes canonical
`{note,formula,universe}` bytes as `material_digest`, then derives the operation
from the Platform session, Hermes session, and material digest. Command and Run
IDs are attempt provenance only. Missing material returns
`status:"needs_input"` with the deterministic question and performs zero
Platform calls. Ask that question unchanged; do not invent the missing formula
or universe. The same canonical material in the same session reuses one
operation across later commands and records only one logical research job.

For complete material, the coordinator enqueues exactly once and returns the
durable `queued` projection immediately. Platform carries the exact expression
as a structured, digest-bound field and reproduces it once in Qlib, then replays
the same target weights in Platform; RD-Agent does not rewrite the supplied
formula or select a different hypothesis. Unsupported expressions return
`research_formula_unsupported` with zero queued jobs. Do not poll or run the worker from the
chat command. The research-only worker and projector later update the same
session's Platform result card. Only `status:"candidate_ready"`,
`terminal:true`, and `outcome:"verified_candidate"` with a valid candidate,
source digest, and content-addressed evidence receipt proves success. `failed`
and `outcome_unknown` never prove a candidate. For a newly completed same-chat
job, the worker then reuses the digest-bound simulated-activation service: a
candidate that passes the DSR, correlation, cost and available-cash checks gets
one $10,000 sleeve. `result_reply.code:"paper_running"` proves activation;
it does not prove a fill. A `paper_activation_failed:<reason>` reply preserves
the verified candidate for inspection or another explicit activation in
`/library`. Existing historical candidates are never swept into running state.
Daily signals and fills remain owned by the installed calendar, not the chat.

For an already registered paper factor, the only Scene-B candidate-book bridge is:

`__HERMES_SCRIPTS_DIR__/hqa-paper-research.sh verify-from-registered <factor_id> <SYMBOL,SYMBOL,...>`

Use it only when the user explicitly asks to verify that registered factor.
The Platform chooses the current NYSE session, generates both raw engine
receipts under one content-addressed job/run root, recomputes the registered
source digest and comparison, then requires the existing DSR, correlation and
cost gates before a single verified-candidate write. Replaying the same
factor/session/universe is idempotent. This command never auto-hangs, never allocates cash and never runs a
paper cycle; the user still clicks the digest-bound action in `/library`.

### `--json` output (D-22 status)

- **Platform `doctor --json` is supported** and is what HQA's doctor watchdog
  already calls. Paper account reads use the verified
  `paper account-show --format json` snapshot contract. Do **not** invent JSON
  flags on other gate commands unless the platform leaf is verified to accept
  them (many still do not).

## 2. Artifact-first: read the log, don't re-scan

For any market / signal / radar / safety question, read the freshest artifact
before running anything. If the options artifact is missing or stale, report
that fact; the read-only gate cannot start a full Futu scan. The user can start
the fixed 34-ticker background task from `/options-radar`, or wait for the
HQA-owned 22:00 schedule.

| Question | Artifact (read last line) | Key fields |
|---|---|---|
| Safety invariants OK? | `__HQA_REPO_DIR__/logs/doctor_watchdog.jsonl` | `alert`, `channel` (`none`/`infra`/`safety`), `safety`, `deviations`, `doctor_exit` |
| Current + historical portfolio risk | `__HQA_REPO_DIR__/logs/portfolio_risk.jsonl` | `status`, `exposure`, `concentration`, `price_quality`, `history_source`, `historical_risk`, `reason_codes`, `limitations` |
| Session structure (full-session VWAP/high-low + RTH OR) | `__HQA_REPO_DIR__/logs/session_structure.jsonl` | `status`, `scope`, `session_date`, `vwap`, `session_high`, `session_low`, `opening_range`; full-session values include supplied premarket bars; quote only last line; missing file → unavailable; never invent GEX/FVG. |
| Any actionable market signal? | `__HQA_REPO_DIR__/logs/signal_watchdog.jsonl` | `has_signal`, `signals[]`, `score_summary`, `artifact_missing`, `thresholds` |
| Pre-market digest / headlines | `__HQA_REPO_DIR__/logs/premarket_digest.jsonl` | `headlines[]`, `doctor_exit`, `aihot_error`, `options` |
| Options recommendations | Platform `GET /api/options/daily-scan?strategy=all&top=20`, or the exact generation named and hashed by `<YYYY-MM-DD>_meta.json` | API: `status`, `len(candidates)`, `scanned_tickers`, `failed_tickers`; meta: `candidate_count`; never guess a legacy fixed JSONL name |
| Options scan run metadata | `__HQA_REPO_DIR__/data/_runtime/agent-v02-work/ai-quant-platform/data/options_scans/<YYYY-MM-DD>_meta.json` | `candidate_count`, `scanned_tickers`, `failed_tickers`, `data_file`, `data_sha256`, `data_line_count`, `finished_at` |
| Latest reviews / post-mortems | `__HQA_REPO_DIR__/review/entries.jsonl` | `event`, `judgment`, `next_rule`, `status` |
| Signal thresholds | `__HQA_REPO_DIR__/data/_runtime/signal_thresholds.json` | `min_score` (required for alert mode); `min_iv_rank` optional |
| Opportunity decisions/actions | `__HQA_REPO_DIR__/opportunities/entries.jsonl` | The watchdog publishes structured `signal_records[]`; do not tail the ledger directly. Use `hqa-opportunities.sh list` for folded `not_actionable`, `unknown`, `acted`, `action_failed`, `expired_coverage_unknown`, or `missed` state. |

The prediction ledger is an event stream, not a latest-run log: **do not tail
its last JSONL line to infer current state**. Use
`__HERMES_SCRIPTS_DIR__/hqa-prediction.sh list` so the strict reducer validates
and folds all created/scored events.

The opportunity ledger follows the same rule: use
`__HERMES_SCRIPTS_DIR__/hqa-opportunities.sh list`; raw last-line inspection
cannot reconstruct decision/action/coverage state.

Deployed refresh wrappers (single-command, absolute path) if an artifact is
stale — use only the authorized wrapper and follow §3 for long-task completion:
`__HERMES_SCRIPTS_DIR__/hqa-portfolio-risk.sh`,
`__HERMES_SCRIPTS_DIR__/hqa-options-radar.sh`,
`__HERMES_SCRIPTS_DIR__/hqa-signal-watchdog.sh`,
`__HERMES_SCRIPTS_DIR__/hqa-premarket-digest.sh`.
Full Futu collect stays on the scheduled `hqa-options-collect` cron or the
user-clicked Platform page action; do not smuggle it through the read-only gate
or launch a competing CLI scan against the formal output root.

## 3. Long tasks and completion

For an already-authorized task that may take more than ~30s, give a progress
update and preserve an exact job/process receipt. Continue until the requested
result and relevant verification are complete, or the selected workflow reaches
its documented Gate or durable handoff. Use a recoverable background path only
when that workflow supports it; `&` alone does not establish recovery or completion.
For managed same-chat research, the documented durable `queued` handoff is
the chat command's completion condition; the worker owns its later result.
Do not poll or run the worker from that chat command.

Return the result in the active conversation. Use
`__HERMES_SCRIPTS_DIR__/hqa-notify.sh "#backtest" "backtest <run_id> done: report=…"`
only when delivery to that exact external destination is already authorized.
The notifier uses `hermes send --to discord` or the existing
`__HQA_REPO_DIR__/logs/notify_fallback.jsonl` when Discord is unconfigured;
configuration and elapsed time do not grant sending permission. Preserve any
existing authorized automation delivery contract. Fast read-only queries and
artifact reads return inline. Task duration does not authorize research, a full
options scan, service changes or a manual paper cycle.

## 4. Safety red lines

- **Manual account and all live-trading writes stay separate explicit actions.**
  The exact `chat-research` call requires complete managed material and the
  exact `verify-from-registered` call requires an explicit owner request; these
  two operations need no second approval. Only a new same-chat job has the
  bounded worker-owned simulated-activation effect documented above;
  `verify-from-registered` remains candidate-only. Manual account changes,
  historical-candidate activation, `paper rebalance`, manual cycles, data ingest,
  full options scans and every live trade path remain outside this authorization.
  A user-requested prediction artifact is not trading authorization.
- **Never flip the safety invariants.** `dry_run=true`, `paper_trading=true`,
  `live_trading_enabled=false`, `kill_switch=true` are load-bearing. Do not run
  commands that disable `paper_trading` or the `kill_switch`. If
  `doctor_watchdog.jsonl` shows `alert: true` with `channel: safety`, surface it
  — do not work around it. `channel: infra` means doctor/platform failed; re-
  check when healthy rather than treating it as a confirmed baseline breach.
- The read-only gate's allowlist remains the trust boundary for queries. The
  two exact wrapper commands with the distinct effects above are explicit
  owner-requested exceptions; do not generalize them into bare `quant-system`.
