# Phase 0 修复与盘点收据（alpha-research-reset v2）

日期：2026-09-15。范围：HQA `docs/plans/2026-09-14-alpha-research-reset.md`（v2）Phase 0 全部任务。执行人：Kimi Code（主代理 + 两个子代理）。本收据不含任何 token 明文。

## 前置状态核对

- 数据断流已在 09-14 22:46 与 09-15 06:15 两个自然周期自行恢复 `ok`（此前 09-10 06:24 起连续 6 周期 `data_unavailable`）。恢复先于本批大部分施工，与 `e7fb6820`（Futu 超时有限重试，09-15 上午部署）同批生效。
- 模拟盘日历触发正常；FutuOpenD 进程自 09-04 持续运行（PID 1287）；本地代理 7897 仍未开。

## T0.0 工作区整理（验收：两仓只剩有意保留的 WIP + 清单）

已完成。两仓 `git status` 均为 0。

- HQA 提交：`f8875ef`（gitignore 缓存目录）、`65640f9`（09-11 硬化补丁：22 个 hqa 模块 + swift + scripts + 27 个测试文件）、`953aac0`（计划/审计/指引文档）、`7040301`（Grok 团队产物归档）、`b204427`（09-09 研究输出）。
- Platform 提交：`fb07791f`（AGENTS.md + neat-freak 引用）、`e5705460`（random_top5_null.py + E2E 证据归档）。
- 有意保留项：无未提交 WIP。`node_modules/` 与 `.understand-anything/` 已入 .gitignore。

## T0.1 只读复现与错误码落账（授权 A1a：不改执行行为）

已完成并部署。

- 改动（Platform `284f4bd7`，仅日志/元数据）：
  - `data/providers/futu.py`：`FutuProviderError` 新增 `ret_code`/`ret_msg` 字段；`_map_provider_failure` 透传 SDK 应用层返回值。
  - `execution/paper_strategy_signal_service.py`：三处 provider 异常边界在 `data_unavailable` 信号的 `metadata.provider_error` 落 `{code, message, ret_code?, ret_msg?}`；非 provider 异常不落该字段（不误标）。
  - `d34/cli.py`：周期记录 `signal_outcomes` 新增 `provider_error_codes`（当日去重排序列表）。
- 测试：3 个文件新增 5 用例（provider ret 字段保持、信号记录结构化落账与持久化、通用异常不落字段、周期码聚合、空码默认）；受影响 7 个测试文件 147 项全绿（EXIT=0）。
- 部署：镜像 ff 至 `284f4bd7`；`install_agent_v02_stack_launchagents.sh` 重换 backend/frontend（受控 EIO 重试后成功）；backend `:8765` `/api/safety/effective` 200。
- 只读复现收据（17:38 +08）：`build_ohlcv_provider(settings, requested="futu")` 取 AAPL 09-08→09-12，ok，4 行，0.64s，最后 bar 09-11（09-12/13 为周末，正确）。
- 验收余项：今晚 22:25 自然周期记录应含 `provider_error_codes` 字段（下个周期自动验证，不手工触发）。

## T0.2 试验账本映射与分类（无需授权）

已完成。交付 `docs/audits/2026-09-15-trial-ledger-mapping.md`（HQA `8003033`）。要点：

- 17 份 intake 作业全部可映射到 trials.jsonl（40 行；#17–39 共 23 行归因 intake）。
- 09-11 09:53–09:54 UTC 窗口恰好 6 份诊断投递（4×HQA-DIAG-* + PARK30-DIAG + 正式 PARK30）；三种计数口径已在文档 §4.1 对齐。
- **0 份满足工程重放条件**（definition digest 全唯一、真实价格快照、完整跑完成绩）→ 全部保留在族内；24 股池族 n_trials=39，排除后仍为 39。
- 纠正 v1 计划归因：主要拦截是 `dsr_failed`（16 份 baseline）与 `correlated_duplicate`（10 个 augmented）；`cost_sensitivity_failed` 仅 1 次。
- 给 T2.3 的标记建议：append-only sidecar `data/trials/trial_marks.jsonl`（本任务未创建，留给闸门 v2）。

## T0.3 暂停自动挂仓（授权 A3）

已完成。镜像 `data/research_intake/policy.json`：`auto_enable` true→false，原子写入保持 0600；变更记录 `policy-changes.jsonl`（before/after/reason/authorization）；正式 CLI `policy` 动作读回 `ok:true, auto_enable:false`。发现、投递、验证不受影响；重开时点为 Phase 2 闸门 v2 评审后由主人执行。

## T0.4 观察层恢复补丁（授权 A1b：worktree 准备，主人审阅后部署）

已完成准备，**待主人审阅后部署**。

- 已部署部分（此前批次）：`e7fb6820` 把 `provider_timeout` 纳入短退避有限重试。
- 本批交付（worktree `${HOME}/programs/.worktrees/phase0-observation-recovery/ai-quant-platform`，分支 `feat/phase0-observation-recovery`，3 个提交）：
  - `67dd330f`：`price_unavailable` 与 `strategy_definition_open_data_unavailable` 的 BLOCKED 计划在同一处理运行内有界退避重试（默认 2 次 × 30s，逐次记录 `metadata["price_unavailable_retry"]`）；过期计划（PENDING 或取价族 BLOCKED、target_date < 处理日）如实转 `MISSED_WINDOW` 并保留原状态/原因；非取价 BLOCKED（现金不足、冻结、authority 类）永不重试永不过期；任何路径都不迟到成交、不用样本数据、不制造成交。
  - `40da086d`：合并 main 的 provider_error 结构化落账，无冲突。
  - `b519d113`：修正 `test_d34_paper_cycle_cli.py` 收据精确断言（main 上同义修复为 `b099b94a`，将来合并时对等）。
- 测试：合并后受影响 12 文件 322 项，313 通过 + 9 既有条件跳过，0 失败；主代理独立复跑 205 项 EXIT=0。密封反例覆盖：持续断供 3 次取价后 BLOCKED 且账户逐字节不变、Day2 过期不再取价、非取价错误不重试、护栏参数表全 fail-closed。
- 部署注意：部署后首个自然运行会把 `private-identifier-001` 的 2026-08-31 `price_unavailable` BLOCKED 转为 MISSED_WINDOW（诚实终态，预期内）；`insufficient_account_source_quantity` 的 BLOCKED 按设计保持。HQA `opportunities.py` 视 blocked 为终态，与 missed_window 转换的对齐属后续 HQA 小补丁（当前路径不触发）。

## T0.5 空分布收据

此前已完成：Platform `scripts/random_top5_null.py` + `artifacts/random-top5-null-2026-09-14/summary.json`（本批已随 e5705460 提交归档）。

## Phase 0 总验收状态

| 项 | 状态 |
|---|---|
| 两仓工作区干净 | ✅ 0 WIP |
| 失败时记录含结构化错误码 | ✅ 已部署并经自然周期验证：09-15 22:35 周期记录含 `provider_error_codes` 字段（无失败时为空列表，正确） |
| 账本映射与分类 | ✅ 文档落盘 |
| auto_enable=false | ✅ 已生效 |
| 连续 ok 周期 | 观察中：当前 3 个（09-14 22:46、09-15 06:15、09-15 22:35），KPI ≥10 需自然周期积累 |
| T0.4 剩余补丁 | ✅ worktree 就绪（3 提交、322 项测试绿），待主人审阅后 ff 镜像部署 |

## 需要主人的事项

1. 审阅 `feat/phase0-observation-recovery` worktree 补丁（T0.4 剩余），批准后再 ff 镜像部署。
2. 是否把本重置计划在 `docs/README.md` 指定为现行计划（当前仍挂 2026-08-19）。
3. Phase 2 闸门 v2 评审后，由主人把 `auto_enable` 重新打开。
