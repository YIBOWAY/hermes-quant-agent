# 09-28 Phase3 审查修复批收据

状态：第二轮独立对抗审查（09-27，67 子代理、逐发现双人复核）确认发现的修复批**本地完成并全量回归**；未部署、未推送远端、未触碰任何冻结产物字节。本收据是 `docs/receipts/2026-09-26-phase3-portfolio-and-window-stage.md` 末尾勘误节所引用的修复记录；Phase2/Phase3 整体仍为 PARTIAL，本批不授予任何准入、资金或启用。

基线：Platform `368a8ac`（与部署镜像一致）/ HQA `d7a7d57`。审查确认 24 项发现；头表数字经逐位复算未被推翻，口径/呈现层修正见 09-26 收据勘误节。本批 Platform 侧代码提交为 `41071f65`（本地 main，未部署、未推远端；部署镜像仍在 `368a8ac`）。

## 代码修复（Platform，13 文件 +422/−45）

1. **准入开关 fail-closed（两条中级发现）**：`admission_activation.py` 新增 `_activation_status()` 区分 `absent / valid / invalid:<reason>`；`configured()` 只在 `valid` 时为真（原先 activation 文件存在但损坏时返回真，属 fail-open）。`capital_requires_authoritative_job` 改为按**存在性**阻断：只要 activation 文件存在（无论能否解析、是否过期），非 authoritative 作业一律不得取得资金资格；文件不存在才回落旧规则。新增公开 `deactivate(settings, reason=...)`：把已封存 activation 移入 `deactivated/activation-<sha12>.json` 并写移除说明（原因、时刻、移除时是否有效、状态摘要），核对 SHA 后解除安装，warm 缓存随即失效；归档目录/文件走 owner-only 约定（0o700/0o600，提交前复核抓出初版 0o755/0o644 疏漏并已修正，测试断言权限位）。
2. **stage 输入变砖语义收紧**：`_verify_membership` 增加安装时不变量 `recorded == cohort ∪ exclusions`，且 unknown 只就在册成员判定——后续新来的 parallel 作业不再使已装开关变砖（原先按原语义它会让 switch 静默失效，恢复成安装前规则）。warm 键拆为廉价的 `_stage_key`（只做 _WARM 字典键）与每次调用都执行的 `_verify_stage_files`（在册成员 job 文件存在且字节未变 + 排除输入 + 历史 + **全部在册审查产物**：控制文件、消费者执行 envelope、alias/provenance 绑定）；warm 窗口只跳过成员关系重推导与消费者重执行，从不跳过文件哈希。第一版修复曾把审查产物扫描也挪到 warm-up，被全量回归中既有的 warm 篡改用例（控制文件/执行 envelope/alias 三类）抓住并纠正。新增 4 项针对性测试（损坏文件阻断旧资金路径、deactivate 后恢复旧规则、后续 parallel 作业不使已装开关变砖、记录成员变更仍变砖），两处既有 monkeypatch 挂点同步改到 `_activation_status`。
3. **统计内核随机流拆分**：`ic_weighted_functional.draw_resample_weights` 原用单一 RNG 顺序驱动实体计数与时间块，切换实体会连带改变时间块，使 entity-toggle 稳定性检查失真。现拆为 `default_rng([seed,0])`（实体）/ `default_rng([seed,1])`（时间块）两条子流。`resample_ic` 输出新增显式 `rejected_draws ∈ {0,1}`，docstring 写明聚合合同：被拒抽样必须计入 attempted 与拒绝总数，不得只统计成功 draw。新增 2 项测试固定此行为。
4. **运行状态口径**：`paper_runtime_status` 新增 `execution_ready`（`status=="running"` 且 configuration 未被阻断），注释明确 `enabled` 只是生命周期位；两侧分支均有测试。
5. **展示路径缓存（已回退）**：曾对 `intake_factor_evaluation.verified_evaluation_chain` 试行 120s 进程内 TTL 缓存以缓解展示路径重复验证开销；全量回归中 `test_intake_factor_evaluation.py` 的篡改检测用例（validation_bytes / raw_prices / tamper_without_writes）证实：以作业正文为键的缓存看不到归档层篡改，验证函数不可缓存。该改动已整体回退（文件恢复基线字节），"展示路径重复全链验证开销"发现保持开放，后续只能以能感知归档内容变化的键设计。**教训记录：验证函数的性能优化不得牺牲篡改可见性。**
6. **配对功效字段**：`portfolio/combiner.py` 新增 `paired_sharpe_power(metrics)`——由 `vs_benchmark.block_bootstrap.se` 给出双侧 5%、功效 80%/90% 的最小可检出效应（MDE），附中文功效说明；`compare_replayed_portfolios` 输出与 `scripts/phase3_portfolio_research.py` 的 paired_reports 均携带 `paired_power`（后者改为单次取 metrics 后复用）。后续新运行自动带 MDE，09-26 run-v1 历史产物不重算、不改字节。
7. **ETF 驱动标签**：`scripts/phase3_etf_research.py` 两处 `return_limitation` 由"dividend reinvestment not established"更正为"QFQ 价格内嵌拆股与分红调整（类全收益）；调整因子未独立重推"。历史冻结输出保持原字节，仅未来运行使用新措辞。
8. **scripts/README 索引补齐（修复全量回归暴露的 09-26 批既有缺口）**：`phase3_etf_research.py`、`phase3_portfolio_research.py`、`rebuild_factor_contributions.py` 三个 09-26 新增入口未登记进 scripts/README（既有 `test_scripts_readme` 因此失败，与本批改动无关，属上批遗留）；已按其实际 docstring 增补"Phase3 research evidence"小节。
9. **前端测试与 09-23 文案变更对齐（既有红灯）**：`4a267d44`（09-23）把 PaperStrategyOpsPanel 标题从"运行状态"改为"执行队列状态"并加"队列为空不代表信号正常或已经成交"免责声明，是有意的措辞收紧，但未同步更新 `test_frontend_paper_ops_read_model_contract.py`，该测试自此一直红（09-21 后两仓未再跑过全量）；已把断言更新为新标题并增断免责声明在场。

## 代码修复（HQA，1 文件）

10. `hqa/research_compute_budget.py`：`intake_sync` 事件在既有 `record_digest` 旁新增 `digest_scope`（取 job 的 `projection`，默认 `full_record`）及口径注释——该摘要只证明实际读到的紧凑投影、不证明完整记录。新增测试钉住该字段与 digest 的逐字对应（预算测试全绿）。

## 文档与证据层（HQA）

11. **勘误登记**：09-26 收据末尾追加"2026-09-27/28 独立审查勘误"（暴露不匹配、SPY 行、共线性、功效、成本脆弱性、4.2549e-10、4507 文件、PG-303 口径、镜像 CSV 时点、唯一 Holm 显著格共 10 项）；`cluster/implementation-note.md` 追加 RNG 拆分与 rejected_draws 合同；`family-c-data/README.md` 追加登记 696 引用=690 价格文件/673 元数据（6 对历史改名共享）；`family-c-raw-pilot/README.md` 以追加勘误块登记("导入阶段"只是时序位置、不推出归属；NONE 一致性只在 2020 窗口成立，2015 窗口 12/105 日约 2% 差异）。**四个文件全部为纯追加、零删零改**（初版曾把两处改成行内改写，提交前复核抓出并已恢复原文 + 纯追加）。
12. **BLOCKED.md 补登第 9 项**：T3.5 对冲口径此前只在收据正文出现、未列入阻断清单；现明确登记（无冻结对冲工具/比例/成本/执行合同，描述性 β 不替代）。
13. **证据自包含**：补交被引用而未跟踪的 `docs/audits/2026-09-23-grok-factor-reliability.md` 及其 5 件证据；`evidence/phase3-continuation-20260926/`（原 17MB 全未跟踪）文字/截图/zip 层入仓、26 份窗口价格 parquet 入新建 LOCAL-ONLY 清单；`evidence/phase3-portfolio-20260926/` 补入 run-v1 根部摘要、36 份配对比较 JSON（约 15MB，承载 bootstrap se，是功效勘误的一手载体）、2 份合并 targets、30 个变体的 result/engine-metrics/trial-registration、family-c 全部响应（含 4 份小 parquet）、deployment 报告；150 份引擎帧 parquet（16.6MB）入新建 LOCAL-ONLY 清单。
14. **Platform 运行原件复制层**：两 attempt 的 303/288 项 PG 消费者 JUnit 与 execution envelope、stage-review、artifact-manifest、封存 activation/stage/qualifier 状态、窗口 input/controls 摘要、两个真实 job、四份 validation、状态前后快照共 35 文件复制到 `activation/platform-attempts/`，逐文件 SHA 核对一致（35/35）；225 项（09-25 owner）与 266 项（09-26 窗口资格）envelope 各 5 文件复制到对应批次目录（10/10 一致）。10.8MB 级 attempt receipt、4.1MB 级 phase JSON、40MB planned-population 与研究报告**不复制**，沿用 09-25 既定约定由 compact 以 path+sha256+bytes 绑定，原件仍在 Platform `artifacts/`；各目录附 LOCAL-ONLY-README / README 说明边界。
15. **既有清单复核**：phase2（7,419 条）与 research-continuation-20260923（1,112 条）未跟踪文件与各自清单逐一比对，前者零缺口，后者 20 条"清单已列且已入仓"的良性重叠、零丢失；phase3-research-20260925 补入 5 件新复制 envelope 与 1 件遗漏的 cloud sync-report。

`output/grok-bot-team/` 两份 routine 源稿 WIP 按 09-25 LOCAL-ONLY-README 与 09-26 收据的既定决定继续保留未暂存，本批不改变该状态。

## 验证

- Ruff：上述全部改动文件通过。
- 聚焦测试（真实默认临时目录、非沙盒）：Platform combiner 46、kernel 29、activation 45、ETF 11；回退/修正后 window_activation + activation + intake_factor_evaluation + external_intake + scripts_readme + frontend contract 六文件 85 项全绿；HQA 预算 52 项全绿。
- 全量回归（非沙盒、默认临时目录、完整日志+junit 留存于 `evidence/phase3-portfolio-20260926/review-fixes-20260928/`）：**HQA 全套 1969 tests / 0 failures / 0 errors / 17 skipped，pytest 自身 exit 0**（`hqa-full-final.xml`）。注意基线差异：09-21 记录的"tests/test_install 5 项迁移 transition 失败"本轮未复现（`tests/test_install.py` 单独 119/119 通过）；本批未触碰该文件，如实记录现象，不声称是本批修复。**Platform 全套 5439 tests / 0 failures / 0 errors / 254 skipped（含 xfail），pytest 自身 exit 0**（`platform-full-final.xml`，于提交前复核修复后的最终字节上运行）。
- 回归纪律事实：本批共跑三轮 Platform 全量。第一轮抓到本批新增的展示缓存缺陷（第 5 项，篡改检测 3 例失败）与 09-26 批遗留的 README 索引缺口（第 8 项，1 例失败）；第二轮抓到第一版 warm 重构把审查产物扫描挪出逐调用路径（既有 warm 篡改用例 5 例失败，第 2 项已纠正为逐调用全量文件哈希）与 09-23 遗留的前端文案断言（第 9 项，1 例失败）；第三轮结果见上。两轮失败集合均在提交前归零。留存：第二轮完整日志、第三轮完整日志与最终 junit、HQA 全套日志在 `evidence/phase3-portfolio-20260926/review-fixes-20260928/`；第一轮日志因当时管道截断未完整留存，失败明细以第二轮完整日志为准（两轮失败因果已逐条定位）。
- 复制完整性：45/45 复制文件 SHA-256 与 Platform 原件一致。
- 提交前独立复核（6 个对抗审查代理，针对暂存态）：三项全过（证据字节完整性 45/45 + 双清单逐一核对、收据全部数字独立复算一致、两仓暂存内容无明文密钥）；三项标记并在提交前修复：(a) `deactivate()` 归档权限 0o755/0o644 不合模块 owner-only 约定 → 已改 0o700/0o600 并加测试断言；(b) family-c-raw-pilot README 两处行内改写 → 已恢复原文改纯追加；(c) 本收据草稿把 `record_digest` 误述为新增（实际既有、本次只加 `digest_scope`）→ 已更正，并补 digest_scope 断言测试。另有一项记录在案的有意权衡：在册集合校验由"完全相等"改为"在册成员相等"（后续新 parallel 作业不再顶砖开关，资金侧由存在性阻断兜底），有专门测试钉住。
- 红线核对：未改任何冻结产物字节（旧标签措辞仍存在于历史输出）；`live_trading_enabled=false`、`AUTHORITATIVE_ENABLED=False`、`release_authorized=false` 未动；未部署、未重启服务、未推送远端；Grok 状态与 routine 未改。
