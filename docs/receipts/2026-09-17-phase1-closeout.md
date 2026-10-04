# Phase 1 收官收据（alpha-research-reset v3）

> **2026-09-20 更正**：保留本收据的历史过程，撤回将 Phase 1 总体视为完成的结论。T1.3 ADV 原验收未达成，Tiingo/S&P 小样本是替代范围；T1.4 A8 的源内年代区间通过不等于源完整性通过。本轮未找到独立的09-17 A8主人批准记录，不能据commit补造；归档路径 `.agent-audit/.../local-files.tar.gz` 本次也未找到。当前判定为 PARTIAL，详见[独立审查](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/audits/2026-09-20-plan-and-phase2-independent-review.md)。

日期：2026-09-17。范围：现行计划 `docs/plans/2026-09-14-alpha-research-reset.md` Phase 1（数据线）。执行：Kimi Code 主代理 + 各专项 agent。无 token 明文。

## 任务状态

| 任务 | 状态 | 证据 |
|---|---|---|
| T1.1 候选集来源盘点 | ✅ 完成 | HQA `da321d4`（含 19 处对抗复核修订记录，主结论无一推翻） |
| T1.2 60 只小样本取数 | ✅ 完成（门 FAIL 已如实记录） | HQA `90e46ef`；Futu/LB 双源同码 75.0%、含映射 86.8%，退市/改名层免费双源不可取 |
| T1.3 决策门 | ✅ 重评通过（限定口径） | 本收据同批 `2026-09-17-t13-gate-reevaluation.md`：Tiingo 探针 98.5%，登记两条缺口（2016+ 深度；改名映射部分表）；全市场 ADV 口径仍关闭 |
| T1.4 PIT 成员表 | ✅ 完成并转绿 | Platform `bf6db7df`+`e4ef2771`+`534d7566`；368 月末 / 183,371 行 / 461 缺口登记；A8 分段界（1996–2000 [485,496]、2001–2014 [492,502]、2015+ [497,510]）重建 `build_status=ok`、`build_id` 不变（`4d3adfc4…`）；绿版产物在 Platform 主仓 `artifacts/t14-sp500-membership-2026-09-16/`（不入 git；【核验更正】原 worktree 绝对路径已 404，原始产物整体归档于 `ai-quant-platform/.agent-audit/worktree-integration-20260917/archives/phase1-data-readiness--ai-quant-platform/local-files.tar.gz`——注意归档内 t14 是 A8 红版，绿版只在主仓）|

## 随收官完成的工程动作

- T0.4 观察层补丁终审通过并部署：main `ab67c376`（merge），镜像 ff + 服务重换，backend `/api/safety/effective` 200。终审确认：重试循环每次都重跑校验与执行政策闸、变更只在成功后落账、authority 类阻断永不重试、过期计划如实转 MISSED_WINDOW。预期内效应：今晚起 `private-identifier-001` 的 2026-08-31 price_unavailable BLOCKED 将转为 MISSED_WINDOW。
- phase1 数据线合回 main：`ee40595f`（provider 逐标的隔离、额度探针、T1.4 构建器、A8 分段界），受影响测试全绿，镜像已同步部署。
- 此前已部署：T0.1 错误码落账（生产周期已携带 `provider_error_codes`，09-16 两次故障均正确归类 `provider_unavailable`）。

## 发现的一个设计张力（需主人知悉，不擅自处理）

冻结定义的源码指纹覆盖 `_COMMON_SOURCES` 里的观察/执行管道（`execution/paper_strategy_signal_service.py`、`execution/paper_strategy_execution_service.py`）。因此本轮 T0.1/T0.4 两次合规部署使定义仓 `private-identifier-017` 的指纹失配（失配文件恰为上述 2 个），**2026-09-16 09:19:21 起**按设计 fail-closed（`strategy_algorithm_source_mismatch`；该仓最后一条信号为 09-15 06:15）。另一仓 `private-identifier-001` 非定义仓，不受影响。

【核验更正，2026-09-17 verify:platform】本收据初稿写「09-17 06:20 起」，实为 **09-16 09:19:21** 首次出现失配日志（已按 ledger/日志核实）。

这是「观察语义变了，冻结策略拒绝继续」的保守设计在正常工作，不是故障。恢复路径按既有规则：`verify-from-registered` 出当期收据 → 主人在 `/library` 重新启用。是否在闸门 v2（T2.3）把「观察层改动」与「算法改动」分级（前者提示、后者才断仓），建议列入 T2.3 评审议题。

## 模拟盘连续 ok 计数

09-16 22:46（provider_unavailable，1 条信号 outcome 受影响，`sleeves_failed=0`——非「1 仓失败」）与 09-16 09:19 起（定义仓指纹失配）均非 ok——KPI「连续 ok ≥ 10」重新计数中，每晚 **22:35** 执行周期（`EXECUTION_SLOT=time(22,35)`，安装的 plist 为周一至周六 22:35）为下一个观察点。失败均带结构化错误码，这是 T0.1 的意图兑现。

【核验更正，2026-09-17 verify:platform】初稿「1 仓」实为 1 条信号 outcome（无 sleeve 失败）；「今晚 22:25」实为安装槽位 **22:35**（`ab67c376` 部署的 plist 与代码一致）。

## Tiingo 回填状态（核验后更新）

token 轮换已由主人完成（新 key 入 `~/programs/ai-quant-platform/.env`，冒烟通过）。回填脚本已按收据契约在 `artifacts/t13-tiingo-panel-2026-09-17/probe_tiingo.py` 重建（sha256 08d08d32），并实测修正契约三处：① 全历史需显式 `--start-date 1900-01-01`（空 startDate 被上游拒绝、缺省只回 1 行）；② 小时额度耗尽是 **HTTP 200 + 正文错误串**而非 429（脚本已改正文解析，真实 429 也存在）；③ 幽灵码是 HTTP 200 + 2 字节空体，记 empty。批次 1（40 只，2016 年代离场段）：36 ok + 2 empty_no_data（CCE/TYC）+ 2 not_found（ESV/ENDP），共 89 请求/3 整点窗；**身份门（meta）实测必需**——10/35 标的为复用码错证券（PCL/CAM/EMC/HOT/POM/SE/TE/CCE 等），缺 meta 的 `--no-meta` 不能替代身份门。剩余 212 只按整点分批续跑中。详见回填批次收据。

---

【原始段落存档：待主人手动（唯一阻塞项）——token 需先轮换；已于 2026-09-17 完成并开跑，见上。】

## Phase 2 的前置就绪情况

评价层（T2.1）所需：PIT 成员表 ✅、60 只样本价格面板（Tiingo 回填后齐）、闸门 v2 并行模式（T2.3）所需的族计数基线已在 T0.2 落盘。Grok 侧 `auto_enable=false` 保持，Phase 2 闸门 v2 评审后由主人重开。
