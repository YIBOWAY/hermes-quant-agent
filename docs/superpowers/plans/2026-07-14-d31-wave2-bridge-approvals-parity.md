# D-31 Wave 2 — Bridge/Chat Foundations, Approvals Mutation, Candidate Apply, Scene-B Reality, Page Parity

> **历史已交付计划。** 下文 worker 指令、旧 chat/approval/candidate 路径和 success
> criteria 都不是现行 NEXT 或授权；当前只按
> [`../../README.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/README.md) 指向的唯一现行计划执行。

> **Delivery addendum (2026-07-15): CLOSED AS PARTIAL D-31.** Candidate apply、Tasks
> 只读模型和 Scene-B Gate 1→Gate 2→Futu final→Gate 3 人工 commit 已完成；有效
> promotion 是 `promo-b7bbab8cf571a5f4ff43aa652aebf3bc`，reviewed commit 是
> `524e791e5e3e22cec12a4166ad8fc3617c735566`，已 cleanup 并进入 promoted registry。
> Task B 最初的浏览器 mutation 方案会在批准时 refetch digest/status，违反 HQA Gate 1
> exact binding 与 Gate 2 no-refetch，因此已回退为只读证据面，不能再按下文 success
> criteria 宣称 UI mutation 已交付。旧 TUI WebSocket 合同因 checkout/source 漂移而
> fail-closed；当前已改用 Hermes official API Server，经平台 server-side GET-only BFF 完成真实 session
> list/detail/messages **只读**接线。chat write、Hermes approval mutation、unified Results 和
> legacy redirects 仍关闭；本轮 session read 无 LLM/provider 调用、无新数据库 migration。
> 权威事实见
> [`../../audits/2026-07-15-d31-wave2-evidence.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/audits/2026-07-15-d31-wave2-evidence.md)，
> 后续见
> [`2026-07-15-d31-wave3-official-api-bff.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/superpowers/plans/2026-07-15-d31-wave3-official-api-bff.md)。

> **For agentic workers:** Use superpowers:subagent-driven-development. Wave 1 three-plan delivery remains complete and partial relative to full D-31.

**Goal:** Close the remaining D-31 gaps listed after Wave 1 acceptance without lying about Hermes readiness: migrate real candidates, open honest Gate 2 approvals in Hermes UI when integrity is verified, replace Tasks placeholder with a real read model, run Scene-B evidence path with human CAS inputs, re-audit Hermes installation and build a fail-closed bridge, and stage old-page parity cutover.

**Architecture:** Keep platform as domain authority and HQA as orchestration. Chat write stays fail-closed until `verify-chat` exits 0 against a source-backed ready contract and matching installation. Approvals mutate only the existing platform review CAS API. Migration `--apply` is explicit, backup-required, and once-only for real data. Page parity never deletes Factor Lab / Backtester / Experiments / Agent Studio until each surface has Hermes-equivalent read paths and human confirmation.

**Tech Stack:** Platform Python/FastAPI/Typer/React/Next/Vitest/Playwright; HQA Python/pytest; Hermes 0.18.2 local gateway; PostgreSQL existing tables only.

## Global Constraints

- Never claim Hermes is fully connected while `verify-chat` ≠ 0 or capability review is `blocked`.
- Browser never receives Hermes bearer keys or provider secrets.
- `POST /api/agent/tasks` is never a Hermes fallback.
- Gate 2 still requires human-supplied candidate-id, expected-digest, expected-status=pending, note; no list refetch into approve.
- Gate 3 never auto-commits, merges, or pushes; main dirty worktree untouched.
- Keep `paper_trading=true`, `live_trading_enabled=false`, kill switch baseline.
- Preserve unrelated dirty files: platform `data/options_universe/earnings_calendar.csv`, `src/quant_system/options/data_refresh.py`, `tests/test_options_data_refresh.py`, `.understand-anything/diff-overlay.json`; HQA `.superpowers/`.
- Real provider/backtest/Scene-B runs only through approved CLI wrappers and receipts; no silent paper/broker mutation.

## Execution order

1. **Task A — Candidate migration apply** (user authorized by Wave-2 kickoff): dry-run again, apply with non-overlapping backup, re-list integrity.
2. **Task B — Hermes Approvals mutation UI**: Gate 2 CAS form for `verified` + `approval_enabled` only; migration/corrupt remain display-only.
3. **Task C — Hermes Tasks real read model**: bind automation runs / research receipts / opportunity summary; still no write unless a later plan adds it.
4. **Task D — Scene-B operational smoke**: Gate 1 source confirm → one-shot final backtest receipt (Futu/Tiingo only) → Gate 3 prepare in isolation (no auto human commit).
5. **Task E — Capability re-audit + bridge scaffold**: reconfirm install fingerprint, start/check loopback 9119, implement platform/HQA bridge that exposes **reads only** until write gates green; never greenwash contract.
6. **Task F — Page parity staged cutover**: inventory Factor Lab / Backtester / Experiments / Agent Studio; implement Hermes-side deep links + optional soft banners; no deletion without separate approval after parity proof.
7. **Task G — Docs + dual-repo verification + service restart evaluation**.

## Non-goals this wave

- Turning blocked chat_write into ready without Hermes source evidence.
- Deleting old four pages without parity proof.
- Automatic Gate 3 git commit.
- Any live trading path.

## Success criteria

- At least one real candidate is `verified` after apply (or documented conflict if apply cannot produce verified without manual repair).
- Hermes Approvals can submit CAS approve/reject for verified pending items and fails closed otherwise.
- Tasks page shows real automation/research evidence, not only “尚未接入”.
- Scene-B has at least one documented real Gate 1 + final receipt + Gate 3 prepare artifact set (or explicit BLOCKED with evidence).
- Bridge code exists; `verify-chat` still honest; chat composer remains disabled until ready.
- Old pages still present; parity plan evidence recorded.
- HQA and platform tests green; docs/README + platform INDEX updated.
