# 试验账本映射与诊断批次分类（T0.2）

日期：2026-09-15。编制：Claude 子任务（只读分析）。对应计划 `docs/plans/2026-09-14-alpha-research-reset.md` T0.2 行与 §10「DIAG 计数不精确；不能按名字排除 → 只有工程重放可标记」。

> **更正（2026-09-16，Claude 对抗复核线 wf_c8e33284-559 独立重算）**：① §2 补充事实「其余 13 份共享 c786475d」实为 **14 份**（17 − 3 个例外），正文已改；② §7「16 份失败作业的 baseline 全部 dsr_failed」实为 **15 份**——HQA-NIGHT-20260910-01 的 baseline 实际通过（§2 表本就写着「b 通过」，原 §7 句与之自相矛盾），正文已改；③ 说明：§3 行号按文首声明为 0-based，「#17–39 共 23 行」= 1-based 第 18–40 行，分解为 20 直接归因 + 3 共享 baseline（0-based #21/#27/#36）。核心结论经独立重算全部成立：n_trials=39、09-11 窗口恰 6 份、0 份工程重放、correlated_duplicate=10、cost_sensitivity_failed=1。更正全文见 `docs/receipts/2026-09-16-phase0-verification.md`。

## 0. 数据源与口径

- 作业：部署镜像 `data/_runtime/agent-v02-work/ai-quant-platform/data/research_intake/jobs/intake-*.json`，17 份（1 completed + 16 failed）。镜像 checkout 只读，本文未改动其中任何文件。
- 账本：镜像 `data/trials/trials.jsonl`，40 行，全部 `skipped=false`（无墓碑行）。
- 族逻辑：Platform `src/quant_system/research/trials.py` `TrialsLedger.trial_sharpes()`——同 `universe_digest` 且 `sharpe` 非空且 `n_periods ≥ DSR_FAMILY_MIN_PERIODS(=20)` 的行计入 `n_trials`；`DSR_DEFAULT_MIN=0.95`。两仓当前 HEAD 中这两个常量在 trials.py:94–95（任务背景提到的 :59 是旧行号）。
- 身份链：intake job → `plans[]`（baseline / augmented 两个 variant）→ `definition_digest`（64 hex）→ `strategy_id = strategy-<digest 前 24>` → trials.jsonl 行 `subject = strategy:<digest 前 20>`；`candidate_id` 是独立随机串（`strategy-<随机24>`），不由 digest 派生。trials 行的 `run_id` 形如 `definition-validation-<40hex>`，与 job 文件里 results 的 `validation-<32hex>` 是两层 id，不能互相 join；job → 账行只能经 definition_digest 前 20 位映射。
- Sharpe 口径：账本 `sharpe` 字段是日频 per-period；年化 = 日 × √252。作业 validation 里的 `platform_metrics.sharpe` 是年化，两者已逐条对账一致（如 #33/#34 日 0.06538 × 15.8745 ≈ 1.0378）。

## 1. 结论摘要

- 17 份作业**全部**在 trials.jsonl 留有至少一行：09-09/09-10 的 5 份老协议作业 baseline 与 augmented 各留一行；09-11 起的 12 份新协议作业每份为 augmented 定义留一行，共享 baseline（digest `c786475d9c16ef25…`）只在评价窗口滚动时重新验证并补一行（共 3 行：#21/#27/#36）。
- 40 行分两个族：24 股池族 `2ff85178dbc1…`（39 行，n=2181–2185，全部计入，**n_trials=39**）；d34 回填族 `57b170f0e118…`（1 行，n=750，**n_trials=1**）。
- 09-11 09:53–09:54 UTC 窗口内恰好 6 份作业：4 份 id 以 `HQA-DIAG-` 开头 + `PARK30-DIAG` + 正式 `PARK30`。逐份判定后 **0 份满足「工程重放」条件**（定义与既有条目完全相同或使用假数据）——5 份诊断作业全部用与正式作业相同的价格快照（`prices_sha256=227700709f222785…`）跑了真实回测且看过成绩，按 T0.2 规则全部保留在族内，**排除工程重放后族计数不变（39→39）**。若按名字排除 5 份诊断行会得到 34，该口径已被计划 §10 评审否决，仅作对照列出。
- 值得注意：5 份诊断作业的 augmented 中有 3 份（DIAG-1、DIAG-4、DIAG-IGNORE）DSR 与成本门都通过，只被 `correlated_duplicate`（0.8187/0.8187/0.8211 > 0.7）拦下；DIAG-1 与 DIAG-4 的表达式数学等价（`Mean((Log($high)-Log($low)),30)` ≡ `Mean(Log($high/$low),30)`），Sharpe、相关系数逐项相同，是同一假设占了两行族计数。

## 2. 17 份 intake 作业总表

时间均为 UTC。失败原因码取 results[].validation.blockers（b=baseline，a=augmented）；`increment` 列是新协议作业的增量目标判定。

| job_id | proposal_id | 提交时间 | 公式 expression | spec | 状态 | 失败原因码 | candidate_id |
|---|---|---|---|---|---|---|---|
| intake-d39bb34ddb719b7913834176 | HQA-20260909-01 | 09-09 09:29 | `$close/Max($close, 252)` | 无 | **completed** | 无（b validated / a paper_running） | b: `strategy-d008f21bff90215476fe27da`；a: `strategy-fb301db0975031c74243e413`（private-identifier-017） |
| intake-ee4c886408190030a646fc68 | HQA-NIGHT-20260910-01 | 09-09 17:58 | `Mean(Abs(Delta($close,1)/Ref($close,1))/($close*$volume),126)` | 无 | failed | b 通过、a `dsr_failed` | b: `strategy-62c7342ee38b0b01981b9474` |
| intake-eba64ba964a7d3ae65b0411e | HQA-NIGHT-20260910-02 | 09-09 18:02 | `-Max(Delta($close,1)/Ref($close,1),21)` | 无 | failed | b/a 均 `dsr_failed` | — |
| intake-30f96c3fa80a0af5f2915810 | HQA-NIGHT-20260910-03 | 09-09 18:07 | `Mean(Delta($close,1)/Ref($close,1),60)/Std(…,60)` | 无 | failed | b `dsr_failed`；a `dsr_failed+correlated_duplicate` | — |
| intake-af4dd42ca6d065af3cc18328 | HQA-20260910-01 | 09-10 02:09 | `Mean(($open-Ref($close,1))/Ref($close,1), 21)` | 无 | failed | b `dsr_failed`；a `correlated_duplicate`（DSR/成本过） | — |
| intake-087a94d944856852e5eb7ea7 | HQA-20260911-WREV5 | 09-11 08:46 | `Mean((Ref($close,1)-$close)/Ref($close,1), 5)` | 有 | failed | b `dsr_failed`；a `dsr_failed+cost_sensitivity_failed`；increment 未达标 | — |
| intake-85bdc719a3b64815258364db | HQA-20260911-INTRADAY21 | 09-11 09:09 | `Mean(($close-$open)/$open, 21)` | 有 | failed | b `dsr_failed`；a `correlated_duplicate`（DSR/成本过） | — |
| intake-5dcf436693517a7bd1a16848 | HQA-20260911-HVRP | 09-11 09:28 | `Mean($volume,5)/Mean($volume,49)` | 有 | failed | b `dsr_failed`；a `correlated_duplicate`（DSR/成本过） | — |
| intake-6c50991d754fc359b7fa175d | HQA-20260911-PARK30-DIAG | 09-11 09:53 | `Mean(Log($close),30)` | 有 | failed | b/a 均 `dsr_failed` | — |
| intake-b54fc6a666759af6cad6ba4b | HQA-DIAG-IGNORE | 09-11 09:53 | `Mean(($high-$low)/$low,30)` | 有 | failed | b `dsr_failed`；a `correlated_duplicate`（DSR/成本过） | — |
| intake-2a7703593751b5eda5836f7e | HQA-DIAG-0-20430 | 09-11 09:53 | `Mean(Log($high),30)` | 有 | failed | b/a 均 `dsr_failed` | — |
| intake-7d529d9b3332c0f6c15d7baa | HQA-DIAG-1-20430 | 09-11 09:53 | `Mean((Log($high)-Log($low)),30)` | 有 | failed | b `dsr_failed`；a `correlated_duplicate`（DSR/成本过） | — |
| intake-72e7e4b62bd274c9fdd0554b | HQA-DIAG-4-20433 | 09-11 09:53 | `Mean(Log($high/$low),30)` | 有 | failed | b `dsr_failed`；a `correlated_duplicate`（DSR/成本过） | — |
| intake-2dbfee391f803488fd22eb71 | HQA-20260911-PARK30 | 09-11 09:54 | `Mean((Log($low)-Log($high)), 30)` | 有 | failed | b/a 均 `dsr_failed`；increment **passed**（a 年化 0.9181 vs b 0.8235，+0.095 ≥ 0.05）但 DSR 门未过 | — |
| intake-21ecd7f7d1d9d8941b2c2df5 | HQA-20260911-KAER20 | 09-12 00:48 | `Abs(Delta($close,20))/Sum(Abs(Delta($close,1)),20)` | 有 | failed | b `dsr_failed`；a `dsr_failed+correlated_duplicate` | — |
| intake-9ae561cbc0959489e2dc4b10 | HQA-20260911-CNTD20 | 09-12 04:53 | `Mean(Sign(Delta($close,1)),20)` | 有 | failed | b `dsr_failed`；a `dsr_failed+correlated_duplicate` | — |
| intake-49ad1e169f873dd17d1a8f62 | HQA-20260911-DVOL63 | 09-12 05:06 | `Mean((Abs(Delta($close,1))-Delta($close,1))/Ref($close,1), 63)` | 有 | failed | b `dsr_failed`；a `correlated_duplicate`（DSR/成本过，a 年化 1.1633 为全账最高 augmented） | — |

补充事实：

- 除 d39bb34d（baseline `3b9de0d5…`）、ee4c8864（baseline `3372edc5…`）、087a94d9 WREV5（周频专属 baseline `12169be0…`）外，其余 14 份作业共享同一份 baseline 定义 `c786475d9c16ef25…`（momentum+volatility 月度 Top5 基线）。【更正：原写 13，2026-09-16 复核修正】
- `strategy_spec` 字段 09-11 起的新协议 12 份齐全（10 键，symbols=null 表示用默认 24 股池），老协议 5 份无此字段。
- 12 份新协议作业带顶层 `evaluation` 块：窗口 2018-01-01 → 09-10 或 09-11，25 个 symbols（24 股 + SPY 基准），cash 10000，佣金 1bp + 滑点 5bp；老协议 5 份无此块。价格快照两个版本：09-11 当天作业 `227700709f222785…`，09-12 作业 `de8c3440a393b0f9…`（窗口多一个交易日）。

## 3. job → digest → trials 行映射

trials 行号按文件顺序 0 起。共享 baseline `c786475d…` 的 3 行归属见表下注。

| job（proposal） | variant | definition_digest | trials 行（trial_id 前 12，日 Sharpe） | blockers |
|---|---|---|---|---|
| d39bb34d（20260909-01） | baseline | 3b9de0d52f94114101ab57483c09cb8a36749bf4272dac3c925bc2523198d4fc | #17 `5aad0dec4bf3` 0.0589 | 无 |
| 〃 | augmented | a75edc7e728285bd32b8b299223a201113b7c42bae255f3fb32b2b9c879d9f1a | #18 `c8529c20746e` 0.0575 | 无 |
| ee4c8864（NIGHT-01） | baseline | 3372edc5962343a5320344e298d1718597d68bf7a1c83761e92c30b31eb6f6dd | #19 `53b30bdb41cf` 0.0586 | 无 |
| 〃 | augmented | 8bd76f79f063e087ecfcdbfc65896826fe276c9d5c75dd84ef7346ce6f3ac843 | #20 `0b4ddb8bab2e` 0.0493 | dsr_failed |
| eba64ba9（NIGHT-02） | baseline | c786475d9c16ef25…（共享，窗口 09-08 首验） | #21 `96869ccd38af` 0.0516 | dsr_failed |
| 〃 | augmented | fd02a86a1262d7b07d9f… | #22 `7307bbcda58a` 0.0483 | dsr_failed |
| 30f96c3f（NIGHT-03） | baseline | c786475d…（复用 #21 缓存） | 无新行 | dsr_failed |
| 〃 | augmented | 367e4a99c473f4037225… | #23 `735ae4023ab2` 0.0508 | dsr_failed + correlated_duplicate |
| af4dd42c（20260910-01） | baseline | c786475d…（复用） | 无新行 | dsr_failed |
| 〃 | augmented | d4d5787f041556197ec5… | #24 `41415a37febd` 0.0587 | correlated_duplicate |
| 087a94d9（WREV5，周频） | baseline | 12169be04a947b89240a2e23… | #25 `d258f23f7b36` 0.0355 | dsr_failed |
| 〃 | augmented | 21b9735a87a8e3afcb07… | #26 `2dcd2552447d` 0.0134 | dsr_failed + cost_sensitivity_failed |
| 85bdc719（INTRADAY21） | baseline | c786475d…（窗口滚动到 09-10，重验） | #27 `4b7c902e52d3` 0.0519 | dsr_failed |
| 〃 | augmented | 48e42d4ba88a9b780093… | #28 `6e987a8226e4` 0.0676 | correlated_duplicate |
| 5dcf4366（HVRP） | baseline | c786475d…（复用 #27） | 无新行 | dsr_failed |
| 〃 | augmented | bce3d2d26de6fc468ea0… | #29 `3d862e77b97a` 0.0628 | correlated_duplicate |
| 6c50991d（PARK30-DIAG）⚑ | baseline | c786475d…（复用 #27） | 无新行 | dsr_failed |
| 〃 | augmented | 8577fd41e88437fefc66… | #30 `373b5c08c3f7` 0.0335 | dsr_failed |
| b54fc6a6（DIAG-IGNORE）⚑ | baseline | c786475d…（复用 #27） | 无新行 | dsr_failed |
| 〃 | augmented | ee00d88c0e818ed899f2… | #31 `38760a892c14` 0.0653 | correlated_duplicate |
| 2a770359（DIAG-0-20430）⚑ | baseline | c786475d…（复用 #27） | 无新行 | dsr_failed |
| 〃 | augmented | bf4d3c78cbcb6e4a6fc5… | #32 `ded6da4b4ca0` 0.0319 | dsr_failed |
| 7d529d9b（DIAG-1-20430）⚑ | baseline | c786475d…（复用 #27） | 无新行 | dsr_failed |
| 〃 | augmented | 3cd50cdb5a2aec8bf3c3… | #33 `a7a3b613cc88` 0.0654 | correlated_duplicate |
| 72e7e4b6（DIAG-4-20433）⚑ | baseline | c786475d…（复用 #27） | 无新行 | dsr_failed |
| 〃 | augmented | 94c0197590ab0d152f3d… | #34 `beb2ec7bf6e4` 0.0654 | correlated_duplicate |
| 2dbfee39（PARK30） | baseline | c786475d…（复用 #27） | 无新行 | dsr_failed |
| 〃 | augmented | dc316b027706e2b96bdd… | #35 `548f13ab3104` 0.0578 | dsr_failed |
| 21ecd7f7（KAER20） | baseline | c786475d…（窗口滚动到 09-11，重验） | #36 `206c65f36d0c` 0.0521 | dsr_failed |
| 〃 | augmented | 9dd9f87d5eba284d77ec… | #37 `718cd9e40b67` 0.0556 | dsr_failed + correlated_duplicate |
| 9ae561cb（CNTD20） | baseline | c786475d…（复用 #36） | 无新行 | dsr_failed |
| 〃 | augmented | a39afdb700822c8cf72f… | #38 `9dfb12abc3df` 0.0478 | dsr_failed + correlated_duplicate |
| 49ad1e16（DVOL63） | baseline | c786475d…（复用 #36） | 无新行 | dsr_failed |
| 〃 | augmented | 3e4715028216fc9a5451… | #39 `4b706e874d3f` 0.0733 | correlated_duplicate |

⚑ = 诊断批。共享 baseline 机制：同一定义在同一评价窗口内只跑一次平台 definition-validation 并只留一行账；窗口终点从 09-08 → 09-10 → 09-11 每推进一次重验一次，产生 #21（09-09 18:05，eba64ba9 触发）/ #27（09-11 09:11，85bdc719 触发）/ #36（09-12 01:05，21ecd7f7 触发）。诊断批 5 份的 baseline 均复用 #27 缓存，未新增基线行——每份诊断作业在账上恰好占 1 行（其 augmented 定义）。

### trials.jsonl 40 行全清单

族：F24 = `2ff85178dbc1…`（24 股池，AAPL ABBV AMD AMGN AVGO BA CRM GD GOOGL HII JNJ LHX LMT MDT META MRK MSFT NOC NVDA ORCL PFE RTX TMO UNH，digest 已按 `universe_digest()` 重算验证）；FD34 = `57b170f0e118…`（AAPL/NVDA/QQQ/SPY）。Sharpe 为日频。

| # | trial_id | ts (UTC) | 族 | n | sharpe | source | subject / 归因 |
|---|---|---|---|---|---|---|---|
| 0 | 0f4c4e0bd86b | 08-18 07:29 | FD34 | 750 | 0.0663 | job-2275084d | d34_a729eaa08c87…（backfilled 回填，非 intake） |
| 1 | 3c4afb1b4960 | 09-09 03:02 | F24 | 2181 | 0.0629 | futu | stocks_momentum_12_2（recorded-study，窗终 09-04） |
| 2 | 08b4f4eab76d | 09-09 03:02 | F24 | 2181 | 0.0353 | futu | stocks_price_multifactor（recorded-study，09-04） |
| 3 | 82ed6c0a75d0 | 09-09 03:02 | F24 | 2182 | 0.0631 | futu | stocks_momentum_12_2（recorded-study，09-08） |
| 4 | 8f83a0f3d5d9 | 09-09 03:02 | F24 | 2182 | 0.0351 | futu | stocks_price_multifactor（recorded-study，09-08） |
| 5 | 91177b652b9b | 09-09 03:02 | F24 | 2181 | 0.0493 | futu | rdagent:rdagent_proposal_1（recorded-study，09-04） |
| 6 | 5239079de5aa | 09-09 03:02 | F24 | 2181 | 0.0464 | futu | rdagent:rdagent_proposal_2（recorded-study，09-04） |
| 7 | 4bf547cdcbb9 | 09-09 03:02 | F24 | 2181 | 0.0544 | futu | rdagent:rdagent_proposal_3（recorded-study，09-04） |
| 8 | 87639efde827 | 09-09 03:02 | F24 | 2182 | 0.0631 | futu | stocks_momentum_12_2（validation-4659c10d…，注册定义 f5efa6d4…） |
| 9 | 8e5cc6f523ca | 09-09 03:18 | F24 | 2182 | 0.0631 | futu | stocks_momentum_12_2（recorded-study 第二批） |
| 10 | 57515334b23e | 09-09 03:18 | F24 | 2182 | 0.0351 | futu | stocks_price_multifactor（recorded-study 第二批） |
| 11 | 57f26d6890d7 | 09-09 03:18 | F24 | 2182 | 0.0444 | futu | rdagent:rdagent_proposal_1（第二批） |
| 12 | d9603f3ac0c3 | 09-09 03:18 | F24 | 2182 | 0.0426 | futu | rdagent:rdagent_proposal_2（第二批） |
| 13 | 65ddf80a5bc3 | 09-09 03:18 | F24 | 2182 | 0.0614 | futu | rdagent:rdagent_proposal_3（第二批） |
| 14 | 0eab4b09d0ff | 09-09 03:18 | F24 | 2182 | 0.0626 | futu | strategy:e3433aa3fcc3ccd33d1d（非 intake digest） |
| 15 | bf7990b115fc | 09-09 04:22 | F24 | 2182 | 0.0631 | futu | stocks_momentum_12_2（definition-validation-2721edc0…） |
| 16 | 8d941d1bde99 | 09-09 05:03 | F24 | 2182 | 0.0626 | futu | strategy:ad92a1e36749af9b3cb7（非 intake digest） |
| 17–39 | 见 §3 映射表 | 09-09 09:29 → 09-12 05:08 | F24 | 2182–2185 | 0.0134–0.0733 | futu | 全部可归因到 17 份 intake 作业 |

即：#0 为 d34 回填；#1–16 为策略研究/注册定义验证（非 intake）；#17–39 共 23 行全部来自 intake（其中 5 行来自诊断批 ⚑：#30–#34）。

## 4. 诊断批次分类（09-11 09:53–09:54 UTC）

### 4.1 份数口径差异（5 vs 6）

- 该 UTC 窗口内实际创建 **6 份**作业：09:53:25 PARK30-DIAG、09:53:37 DIAG-IGNORE、09:53:50 DIAG-0-20430、09:53:51 DIAG-1-20430、09:53:53 DIAG-4-20433、09:54:20 PARK30（正式提案）。
- 计划 §0「一批 6 份，其中 4 份 id 以 `HQA-DIAG-` 开头」与证据一致。
- 「文件含 `HQA-DIAG` 字样的 5 份」是 grep 口径：4 份 `HQA-DIAG-*` + 正式 PARK30（其 hypothesis 正文写着「诊断中误 submit 的 HQA-DIAG-* / PARK30-DIAG 可忽略」）；`PARK30-DIAG` 自身文件不含字面 `HQA-DIAG`。三种口径（窗口 6 / 诊断意图 5 / grep 命中 5 含 1 份正式）在此对齐，无第 7 份。

### 4.2 逐份分类

判定规则（计划 T0.2）：定义与既有条目完全相同 **或** 使用假数据 → 工程重放（可从 DSR 族计数排除）；真实数据且看过成绩 → 保留在族内。6 份作业共享同一 source_title/hypothesis（Parkinson 1980 低波代理），只有表达式不同。

| 作业 | 表达式 | 定义与既有条目相同？ | 假数据？ | 看过成绩？ | 分类 | 理由 |
|---|---|---|---|---|---|---|
| PARK30-DIAG (6c50991d) | `Mean(Log($close),30)` | 否（digest 8577fd41… 全新） | 否（px_sha 2277007… 同正式作业） | 是（a `dsr_failed`，留账 #30） | **保留在族内** | 真实数据真实回测；但表达式与自身 hypothesis（`0-Mean(Log(H/L),30)`）不符，属诊断占位式，建议另标 `diagnostic_real_data` |
| DIAG-IGNORE (b54fc6a6) | `Mean(($high-$low)/$low,30)` | 否（ee00d88c… 全新） | 否 | 是（a DSR/成本过，`correlated_duplicate` 拦，留账 #31） | **保留在族内** | 真实数据；id 自带 IGNORE 只是提交者意图，不构成排除条件 |
| DIAG-0-20430 (2a770359) | `Mean(Log($high),30)` | 否（bf4d3c78… 全新） | 否 | 是（a `dsr_failed`，留账 #32） | **保留在族内** | 真实数据；价格水平占位式，同上另标 |
| DIAG-1-20430 (7d529d9b) | `Mean((Log($high)-Log($low)),30)` | 否（3cd50cdb… 全新） | 否 | 是（a DSR/成本过，corr 0.8187 拦，留账 #33） | **保留在族内** | 真实数据；与 DIAG-4 数学等价，建议假设登记簿标 `duplicate_hypothesis` |
| DIAG-4-20433 (72e7e4b6) | `Mean(Log($high/$low),30)` | 否（94c01975… 全新） | 否 | 是（留账 #34，指标与 #33 逐项相同） | **保留在族内** | 同上；与 DIAG-1 是同一假设的两行族计数 |
| PARK30 (2dbfee39) | `Mean((Log($low)-Log($high)), 30)` | 否（dc316b02… 全新） | 否 | 是（a `dsr_failed`，留账 #35；increment passed） | **保留在族内**（正式提案） | 与诊断批同窗但为正式投递；其正文自述诊断件可忽略 |

结论：**本批 0 份工程重放**。5 份诊断件不满足任何一条排除条件——定义 digest 全部唯一（不与既有条目相同）、价格数据为与正式作业相同的真实快照、验证完整跑完并记录了成绩。计划根因表「09-11 六份诊断批次的真实数据回测进入了同 universe_digest 试验族」与账本证据一致。

## 5. 族计数（DSR `n_trials`）

按 `trial_sharpes()`（同 universe_digest、sharpe 非空、n_periods ≥ 20）：

| 族 | 行数 | 计入 n_trials | 说明 |
|---|---|---|---|
| F24 `2ff85178dbc1…` | 39 | **39** | 全部 n≥2181、sharpe 非空；16 行非 intake + 23 行 intake（含 5 行诊断批） |
| FD34 `57b170f0e118…` | 1 | **1** | d34 回填，n=750 |

- 排除工程重放后：**F24 仍为 39，FD34 仍为 1**（本批工程重放数为 0）。
- 对照口径（被 §10 否决的按名排除）：删掉 #30–#34 后 F24 = 34。此行仅说明差异，不得执行。
- 对闸门含义：当前 24 股池族的 N=39 含 5 行诊断件与 1 对数学等价重复（#33/#34）。DSR 阈值随 N 与族内 Sharpe 方差变动，T2.3 重算族（按收益定义版本化）时应连同本标记一起重算，并在切换评审里列出「若诊断件当时被排除，历史 dsr_passed 结论是否改变」的对照。

## 6. 给 T2.3 闸门 v2 的标记建议

不改 `trials.jsonl` 任何历史行。建议新增 append-only sidecar：

- 位置：`data/trials/trial_marks.jsonl`（与 trials.jsonl 同目录；源码仓语义，部署镜像随服务运行落盘）。实现归 T2.3，本任务不创建该文件。
- 行 schema（建议字段名）：
  - `mark_id`：sha256(trial_id + mark + marked_at) 前 24，幂等去重；
  - `trial_id`：对应账本行；`strategy_definition_digest`：subject 级键（非 strategy subject 可为 null）——T2.3 从 strategy_library validations 按收益定义重建族时，digest 键可随重算存活，trial_id 键用于现账对照；
  - `universe_digest`、`window_start`/`window_end`：便于族重算时过滤；
  - `mark`：枚举 `engineering_replay`（定义相同或假数据，从 n_trials 排除）/ `diagnostic_real_data`（真实数据、计入，仅标注来源）/ `duplicate_hypothesis`（计入，链接到canonical 假设）/ `genuine`；
  - `reason`：人类可读理由；`evidence`：`{job_id, proposal_id, prices_sha256, note}`；
  - `marked_by`、`marked_at`、`supersedes`（改标只追加新行指向旧 mark_id）。
- 消费规则：闸门 v2 组装族时 join sidecar；未标记 = 计入；仅 `engineering_replay` 从 n_trials 剔除；`diagnostic_real_data`/`duplicate_hypothesis` 计入但进报告；假设登记簿按 原则 3 只增结构，用 `duplicate_hypothesis` 把 #34 链接到 #33 的 canonical 假设。
- 建议首批种子标记：#30–#34 → `diagnostic_real_data`；#34 → 追加 `duplicate_hypothesis`（canonical = #33 的定义）；本批无 `engineering_replay`。

## 7. 与计划/任务假设不符或需修正的事实

1. 计划根因表称「提案自报的换手容忍度 50 与线性成本罚项叠加拦下 12 份提案中的 8 份」。账本 blockers 中 `cost_sensitivity_failed` 只出现 **1 次**（WREV5 augmented，turnover 511.6）；真正的主要拦截是 `dsr_failed`（16 份失败作业中 **15 份**的 baseline dsr_failed——HQA-NIGHT-20260910-01 的 baseline 实际通过，§2 表中为「b 通过」；原句写「全部」与 §2 矛盾，2026-09-16 复核修正；augmented 9/16）与 `correlated_duplicate`（10 个 augmented，其中 7 个 DSR+成本已过、仅被相关门拦下）。若「8/12」指投递前提案层筛除，本账本无证据，建议计划修订时改写或补出处。
2. 任务背景「DSR_DEFAULT_MIN=0.95 在 :59」：两仓当前 HEAD 均为 trials.py:94（`DSR_FAMILY_MIN_PERIODS=20` 在 :95）。
3. PARK30 的 `increment` 判定为 passed（augmented 年化 0.9181 超 baseline 0.8235 约 +0.095 ≥ 0.05 自报目标），但 DSR 门未过，作业仍 failed——增量目标达标不等于准入。
4. 族键只有 `universe_digest`：WREV5 是周频定义，其 2 行（#25/#26）与月度定义同族计数；T2.3「族按收益定义版本化」需要覆盖这一点。
5. 诊断批 3 份 augmented（DIAG-1/DIAG-4/DIAG-IGNORE）DSR 与成本门全过、仅相关门拦下；若当时无相关门，这 3 份诊断件会走到自动挂仓——支持 T0.3 暂停自动挂仓与 T2.3 相关门重估的必要性。
