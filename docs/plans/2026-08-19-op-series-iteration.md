---
name: OP 系列全项目迭代
overview: 在观察闭环跑稳的前提下，先完成 OP0 诚实止血与 OP0n 审计冻结修复，再按 OP1–OP5 交付卖方推荐、筛选与买方助手、导航收敛和两座桥。
todos:
  - id: handoff
    content: O 系列收口后：neat-freak 落盘本计划为唯一现行计划，改 README/AGENTS.md 指针，继承条款原文搬入
    status: completed
  - id: op0
    content: OP0 诚实止血：OP0a–OP0h、OP0a-2、OP0i、OP0j–OP0m
    status: completed
  - id: op0c
    content: OP0c VIX 短路 + 缓存年龄闸
    status: completed
  - id: op0d
    content: OP0d Market Sentiment 缺输入失败
    status: completed
  - id: op0a
    content: OP0a min_score 150→71，绑定 radar 0–100 模型
    status: completed
  - id: op0a2
    content: OP0a-2 镜像 scan-dir + 量表闸 + 08-18 补录 + 与 OP0b 合成部署
    status: completed
  - id: op0b
    content: OP0b 聊天欢迎语改真话
    status: completed
  - id: op0i
    content: OP0i hung-effect 只计真实成交日
    status: completed
  - id: op0f
    content: OP0f momentum honor short_window + 已挂描述注记
    status: completed
  - id: op0f2
    content: OP0f-2 short_window default 0；skip>=1 honor；MA spread 要求 >=1
    status: completed
  - id: op0e
    content: OP0e 预算计量失败告警
    status: completed
  - id: op0g
    content: OP0g 财报日历 Nasdaq 稀疏则 yfinance 兜底
    status: completed
  - id: op0h
    content: OP0h Settings 文案与 navConfig 对齐
    status: completed
  - id: op0j
    content: OP0j 台账卫生（镜像权威 + 真实 trial 补录 + 夹具行排除注记）
    status: completed
  - id: op0k
    content: OP0k 落账强制性（回测形入口必 append 或 skipped tombstone + N对账）
    status: completed
  - id: op0l
    content: OP0l 挂闸 2× 成本 fail-closed（缺 turnover → cost_unmeasured_blocked）
    status: completed
  - id: op0m
    content: OP0m sortino/calmar 两对数字找锚或盖转述未落账
    status: completed
  - id: op0n
    content: OP0n 审计冻结修复批：F1 DSR 家族、F2 效果与晨报、F3 挂仓账本、F4 遥控诚实
    status: completed
  - id: op0n_f1
    content: OP0n-F1 DSR 家族：成功 experiment 全量落宿主 trial + kurtosis + 严格 N 对账 + 历史只读重算
    status: completed
  - id: op0n_f2
    content: OP0n-F2 效果与晨报：每个 sleeve 的历史 NAV、实际成本、同日 SPY 与一致晨报口径
    status: completed
  - id: op0n_f3
    content: OP0n-F3 挂仓账本：hang 复用 canonical repository、锁和 pending/finalize；live 分裂只读对账
    status: completed
  - id: op0n_f4
    content: OP0n-F4 遥控诚实：非幂等写不盲重试；失败/book_only 上卷；取消 hang_if_pass 快捷语义
    status: completed
  - id: op1
    content: OP1 卖方推荐页：curated_wheel.csv（含 BRK.B）+ 硬门/EV 评分升级 + Top20 表格 + 调度改策展每日/宽宇宙每周
    status: completed
  - id: op1r
    content: OP1r 推荐可用性：22:00 自动更新 + 页面后台更新 + IVR 冷启动不阻断 + 部分结果与紧凑中文六态
    status: completed
  - id: op2
    content: OP2 卖方筛选器升级：共用新评分核，保留侧栏独立路由与自由查询
    status: completed
  - id: op3
    content: OP3 买方助手升级：spread 成本硬门 50%、LEAPS δ 0.75-0.85、reward_risk 排序、核实并接通 vol 腿输入
    status: completed
  - id: op4
    content: OP4 改名与导航收敛：值班→今日全局改词、当前 10 项侧栏、别名 301、collection 翻转卡、候选 library 深链、死组件与打样下线
    status: completed
  - id: op5
    content: OP5 唯一产品链：same-chat 自然语言研究回聊 verified，Scene-B verify-from-registered 进同一候选账过三闸，/library 才可显式挂仓
    status: completed
isProject: false
---

# 全项目更新迭代计划（OP 系列）

> **历史计划（2026-09-20 校正导航）**：已由 [Alpha Research Reset](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/plans/2026-09-14-alpha-research-reset.md) 取代。下文“唯一现行”“接班点”和当时状态是历史原文，不作为当前施工队列。当前进度看 [文档入口](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/README.md)。

状态：**唯一现行计划**（2026-08-19）。按前任 §0 的接班方式**替换**
[`2026-08-18-first-hang-and-observation.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/plans/2026-08-18-first-hang-and-observation.md)
（W1–W4 / O1–O4 已交付，盖历史印）。切片名 **OP0–OP5**；2026-08-20
独立审计后在 OP1 前插入 **OP0n** 冻结修复批（F1–F4）。

产品名不变：个人量化助手。编排层 Hermes-quant-agent，领域后端 ai-quant-platform。

> **现役状态印（2026-08-28）：** OP0–OP5 与 OP1r 均已完成，整体仍为
> **READY_FOR_REVIEW，不是 SEALED/PASS**，没有自动 NEXT。稳定代码锚点为
> HQA 调度/消费 `15e9c4c`、Platform OP1r `43321bb`、物理 EV/除息修复
> `a307b77`、Platform 浏览器工作流 `9d0efee`/`b0615fd`、HQA canonical 账户 wrapper
> `d51e376`；current source/mirror HEAD 必须现场重查。当前接班点为 §13.39；实现、
> 隔离扫描与可变的正式快照
> 必须按该节指向的独立收据分开读取，runtime readiness 仍须现场重查。

> **OSS-GUARD-1（2026-08-31，same-chat guard slice，不是 NEXT）：** 只给现役 Hermes
> skill 源卡增加 artifact-first fail-closed 纪律；`kain26/price-action-skill`、
> `tristcoil/zero-sum-public`、`cinar/indicator`、`qusong0627/QuantMind`、
> `pseudo-longinus/quant-buddy-skills` / `quant-buddy-view` 保持树外，不安装、
> 不调用、不作为数据源或产品目标。

> **STRUCT-ARTIFACT-1（2026-08-31，same-chat follow-on，不是 NEXT）：** 增加
> fixture-driven 的只读 session-structure 计算器；本片不接 live Futu。

> **PIT-IDENTITY-1（2026-08-31，same-chat correctness follow-on，不是 NEXT）：**
> Platform `6e1c087` 让回测结果与 trial 保留实际命中的 universe snapshot、原 digest
> 和显式 `static_snapshot / dated_snapshot / adhoc`；本片未扩 HTTP、未部署、未触碰交易。

## 0. 接班与授权

主人以 2026-08-19 任务书授权：O 系列收口后，neat-freak 落盘本文为唯一现行计划，
改 `docs/README.md` / `AGENTS.md` 指针，把观察日、化石、S 系列逐项授权条款
**原文**搬入，再从 OP0a 起施工。每做完两片停下交收据，等审核后再继续。

主人于 2026-08-20 明文同意独立审计复核后的 OP0n/F1–F4：OP1 暂停；一片一次、
失败测试先行。已挂 d489 不自动摘、不回滚已有纸面成交，只追加纠错/重算注记；
a604 继续只读。live `[私有金额省略]` 账本分裂只读对账，正式修账另授权。取消
`hang_if_pass` 快捷语义：研究一律先停已验证候选，挂上须候选生成后另下绑定 digest
的命令。F1–F4 不碰 `paper_cycle.py`、sleeve 生成/成交路径，不开 mandate、不派研究、
不挂新东西、不手搓观察日。

- 草稿源：`docs/plans/2026-08-19-plan-OP-系列全项目迭代.md`（接班后删除，避免双源）。
- 落盘路径：本文 `docs/plans/2026-08-19-op-series-iteration.md`。
- 观察闭环已由前任 W3/W4/O1–O4 装好；本计划不碰 `paper_cycle.py` 与 sleeve 执行路径。
- 不推远端。不改 DSR 0.95 / 去重 0.7 / 1bp+5bp。trials append-only。
- 一片一次，先失败测试。镜像只 fetch/ff。收据禁止打印 token 明文。

**纪律：** 一片一次、先失败测试；受影响路径的聚焦 pytest/vitest、相关静态检查与
最小真实只读收据闭合后停止，本地提交不推。两仓全套不是逐片验收门槛。
时序：OP0 已完成；先做 OP0n F1→F2→F3→F4 并冻结复审，再恢复 OP1–OP5，
OP2/OP3 可并行。

**本计划明确不做：** 纸面期权成交路由（大产品决策，另立计划）、S1/S2/S3、
公开 composer cutover、实盘。

## 1. 产品合同（原文继承）

本机、单用户、模拟盘。每天只做五件事：**盯盘、复现、回测、已启用模拟运行的策略每天跑、看效果**。
`live_trading_enabled=false`。LLM 只做研究与摘要，交易决策全部走确定性代码。
双引擎通过 ≠ 已启用模拟运行；启用必须绑候选 digest；模型说做过必须有**无正文收据**。
本地 `chat_write_ready` 可在 `local_trust` 下开启；`public_chat_write_ready`、
`public_write_authorized` 与 `release_authorized` 保持关。手工 Scene-B 与任何 live
资格仍走 Gate 1/2/3。

**别做清单：** 多空辩论交易员、第三条研究车道、为完成任何步去造观察日/造数据、
LLM 碰订单路径、把视觉大改当完成条件。正式页不许 mock 已启用策略仓。`/desk-preview`
与假 blotter 已下线，只保留历史收据，不得当现役入口。

## 2. 观察日 / 化石（原文继承）

- **观察日：** 已有一条 digest-bound 正式 sleeve；`com.aiquant.d34-paper-cycle` 已安装并
  load。观察只由其 **06:15 周二–周六信号 + 22:25 周一–周六成交**日历自然触发；
  机器关机错过不补跑，禁止 kickstart 或手工 `paper-cycle` 冒充观察日。load/runs/last
  exit 属于可变运行态，操作前必须用 `launchctl print` 现场重查。
- **化石：** live 4 个 `not_book_bound` 仓、隔离夹具/种子仓，只读可见，不计官方账。

前任 §5 两步走原文（前任 W4 已执行；本计划不再重做）：

1. 先书面核对 mandate 仍是 revoked、`QS_D34_WORKER_ENABLED` 仍是 false
   （研究厂不随观察一起醒）；
2. `launchctl load -w ~/Library/LaunchAgents/com.aiquant.d34-paper-cycle.plist`
   开始观察日；停止观察用 `unload -w`，与研究厂无关。

**禁止**把 `QS_D34_WORKER_ENABLED=true` 当观察开关——worker-once 本体是旧研究厂
（会排队研究作业、激活 canary），mandate 若再被激活会整套醒来。paper-cycle 命令
不碰 mandate/job/registry/docker/LLM（有测试锁死）。

**2026-08-19 历史现场（接班时）：** W3 已挂 `artifact-d489583fb04bdc04` →
`private-identifier-001`；W4 已 load `com.aiquant.d34-paper-cycle`；O2 排程为
**06:15 周二–周六 + 22:25 周一–周六**。2026-08-18 22:25 因关机缺席（不补跑）。
2026-08-19 06:15 已自然触发（`runs=1` / last exit 0；1 signal / 1 execution created /
0 filled）。本计划不改 plist、不 kickstart、不手搓成交窗。

## 3. 减法（S 系列：主人逐项明文授权才动）

`/quant-goal` 与本文切片均禁止自动施工 S 系列。

| 项 | 内容 | 前置条件 |
|---|---|---|
| S1 | 隔离预览栈（:3002/:8876/quantplatform_coo）语义并回 live，结束三栈并存 | 主人明文「并栈」；`coo-unify` 先行合流 Phase B。S1 侦察：现在 merge 会冲掉统计闸 |
| S2 | 权威层减法：mandate/version CAS、人闸收缩到「涉及真实资金路径」的最小集合，纸面研究全走收据+digest+audit | 主人明文「砍权威层」，逐闸点名 |
| S3 | LaunchAgent 收敛：值班 cron 一组 + 观察 agent 一个 + 平台服务，其余退役 | 主人明文「收敛 agent」 |

保留三条底线：**收据真实性、digest 绑定、实盘常关**。

## 4. 红线

前任 / Phase B / DH / recovery / first-voyage / first-hang 红线全部有效。另：

- `live_trading_enabled=false`。不推远端。不改 DSR 0.95 / 去重 0.7 / 1bp+5bp。
- **挂闸 2× 成本 fail-closed**（2026-08-19 主人批复授权语义变更，OP0l）：
  turnover 缺失 → `cost_unmeasured_blocked` 拒绝，不许当「无法计量就放行」。
- **观察槽不许自动补跑。** 缺席如实记。在线/开机问题走 `pmset` 定时开机，须另行授权。
- **收据分类：** 数字收据须台账或运行产物锚点；代码态收据须 `file:line` + 可复现命令 + pytest 摘要行。无锚点数字一律当未发生。
- Trials 台账 append-only，不许删改历史 trial 来「洗白」一个候选。权威台账是**部署镜像** `data/trials/trials.jsonl`（OP0j）。
- 不开新 mandate、不续旧 mandate、不发明研究。主人在 same-chat 给齐 note、executable
  formula/rule 与 ordered universe 时，可幂等派发唯一 research-only operation；缺项同聊
  追问且 0 入队，成功只停 verified candidate。
- 禁止自动挂仓。启用模拟运行只允许主人在 Platform `/library` 对精确 candidate digest
  执行 owner/CSRF-bound 动作；same-chat、worker、`verify-from-registered` 与模型散文均
  不能分配现金或替用户点击。闸拒绝如实收场，不调参、不盲重试。
- 一片一次，先失败测试。同一步两次失败 → 停。单步卡 40 分钟 → 停。
- 镜像只 fetch/ff，不许 edit/commit/rebase/push。
- 收据禁止打印 token 明文，只记长度与 sha256 前 8 位。
- 8/15–8/18 已印刷晨报归档逐位不动。
- 不得为让任何指标「看起来过」而调宽阈值。
- **不许 kickstart / 手搓真实观察周期。** `--as-of` 只许配 `--dry-run`。
- 每天 21:00–23:30 北京时间禁止镜像 fetch/ff 与任何 kickstart。
- 本系列不碰 `paper_cycle.py` 与 sleeve 执行路径。
- 主人已锁定、不许「优化」掉：期权筛选、买方期权保留侧栏独立路由；新增期权推荐页；
  改名方案 A（今日 / Hermes 助手 / 今日盯盘）；策展宇宙含 BRK.B。

## 5. OP0 — 诚实止血（OP0a–OP0h、OP0a-2、OP0i–OP0m）

| 片 | 内容 | 锚点 |
| --- | --- | --- |
| OP0a | `min_score` 重标定：评分已改 0–100 制，阈值 150 永不触发，机会账摄入自 08-18 静默归零。按新分分布重定（建议按旧阈值对应分位数映射），阈值文件与评分模型版本绑定 | `Hermes-quant-agent/data/_runtime/signal_thresholds.json`；消费方 `hqa/signals.py`、signal_watchdog |
| OP0b | 聊天欢迎语改真话：删除「派研究或挂仓写在同一条输入里，不必先填公式或股票池」的虚假许诺，改为描述真实能力（只读问答 + book 查询） | 平台 `src/frontend/components/hermes/desk/HermesDeskChatRail.tsx` |
| OP0c | VIX regime 补当日短路（如现值 ≥35 直接 Elevated、≥45 直接 Panic，密度判定只能升级不能压制）+ 缓存最大年龄闸（超 N 个交易日陈旧 → regime=Unknown 并告警，不许静默冻结） | `src/quant_system/options/market_regime.py`、`vix_data.py`、`data_refresh.py` |
| OP0d | Market Sentiment 二选一：接真输入（缺输入即 `insufficient_inputs` 失败）或从工具页下架。禁止零输入恒 `risk_on` | `src/quant_system/options/local_research.py` |
| OP0e | 预算计量失败判定：作业成功 + 有 LLM 调用 + `ACC_COST` 增量为 0 → 记 `d34_budget_metering_failed` 告警（不伪造数字），收据与 mandate 台账带该标记 | `src/quant_system/d34/research_driver.py`、`rdagent_qlib_runtime.py` |
| OP0f | 论题-表达式漂移修复：momentum 模板 honor `short_window`（skip-N 应为 `Ref($close,N)/Ref($close,N+window)-1`）或对带 `short_window` 的 momentum 提案显式拒绝；给已挂候选 `artifact-d489583fb04bdc04` 的描述加更正注记（不改写历史收据）；收据记录主人已知情「实际跑的是普通 21 日动量」 | `src/quant_system/d34/research_driver.py` |
| OP0f-2 | skip-1 可表达：`short_window` ge=0 默认 0；momentum `skip>=1` honor；`moving_average_spread` 要求 short_window>=1；同步 schema/LLM 提示；历史 digest 源码不重渲染 | `research_driver.py`、`rdagent_qlib_runtime.py` |
| OP0g | 财报日历修复：`earnings_calendar.csv` 仅约 19 行、刷新在 Nasdaq 源失败——修采集或换源（yfinance 兜底），OP1 的财报硬门依赖它 | `data/options_universe/earnings_calendar.csv`、collect 任务 |
| OP0h | Settings 文案与 `navConfig` 对齐（期权页实际在侧栏却写着不在） | `src/frontend/.../settings`、`navConfig.ts` |
| OP0a-2 | `OPTIONS_SCAN_DIR` 指向镜像数据根；policy 量表 [0,100] 下，扫描含 >100 分或缺 `candidate.seller_score` 一律拒收并显式日志；CLI `--min-score` 过同一量表闸；闸就位后补录 2026-08-18 | `hqa/config.py`、`hqa/signals.py`、opportunity_cli / signal_watchdog / signal_catchup |
| OP0i | hung-effect inclusion 对齐自身 docstring：只有 `fill_notional>0` 或官方成交标记的日子才算观察日。用 2026-08-19 信号日无成交样本钉住。仅动报告组件 | `hung_sleeve_effect.py` |
| OP0j | 台账卫生：真实研究 trial 补录镜像并带 provenance；文档钉死权威台账=镜像；收据写明夹具行已被 `DSR_FAMILY_MIN_PERIODS=20` 排除在家族外 | 镜像 `data/trials/trials.jsonl` |
| OP0k | 落账强制性：枚举 backtest API/CLI、experiments、factor-lab、strategies 复现等全部回测形入口；凡产生绩效评估必 append trial 或显式 `skipped` tombstone；加 N(跑)=N(账) 对账 | trials ledger + 各回测入口 |
| OP0l | 挂闸 2× 成本改 fail-closed：turnover 缺失 → `cost_unmeasured_blocked` 拒绝。本批复即闸语义变更授权 | hang / cost_sensitivity |
| OP0m | README 中 sortino 2.055/calmar 2.554 与 3.135/2.856：有运行产物锚点就补引，否则盖「转述未落账」 | `docs/README.md` |

## 5.1 OP0n — 审计冻结修复批（F1–F4）

2026-08-20 独立审计与复审确认四条会改变产品可信结论的因果链。冻结具体 F 编号，
本批不因施工中发现的新问题扩容；新发现只报告，由主人决定是否另开批次。

| 片 | 唯一范围 | 完成的样子 | 片内禁止 |
| --- | --- | --- | --- |
| F1 DSR 家族 | 每个成功 D34 experiment 以稳定 job/run/digest 身份落宿主 append-only trial；修正 plain kurtosis；补严 OP0k 的 missing/extras/重复 run 对账；用不可变 receipts 只读重算 d489/a604 | 新夹具作业 `成功 experiment 数 = 宿主 trial 数` 且重放幂等；kurtosis 对固定样本与独立公式一致；d489/a604 重算有输入、命令、输出锚点；d489 只追加注记，a604 只读 | 不删改历史 trial；不把历史重算直接写入 live trial/book；不解挂；不新跑研究；不 ff 镜像，等主人复核 F1 后再决定部署 |
| F2 效果与晨报 | 只改报告链：按正式 sleeve 自身 cash+lots 与当日价格重建历史 NAV；读取真实 fill commission；同日 SPY；晨报同源 | 首夜 sleeve equity 约等于 cash+NVDA 市值；turnover 不再为 105；成本非 0；SPY 有值或显式 unavailable；晨报不把 cash 写成市值 | 不使用全账户 NAV；不碰 `paper_cycle.py`、signal/execution；不改已印刷 8/15–8/18 晨报 |
| F3 挂仓账本 | `hang_candidate` 复用 account repository factory、canonical 锁与 pending/finalize 恢复协议 | throwaway canonical DB 中 allocation/sleeve/ledger 同账，故障可恢复且无 file account 旁写；live 只出只读差异收据 | 不修 live `[私有金额省略]` 分裂、不新挂、不迁移正式库、不碰成交路径 |
| F4 遥控诚实 | GET 可有界重试，非幂等写禁止盲重放；`data_unavailable` 区分日历跑过/信号失败；`book_only` 显示未入队；删除/禁用 `hang_if_pass` 快捷入口与虚假回执 | 模拟响应丢失仍只写一次；页面不把 `data_unavailable`/`book_only` 写成功；前后端不再发送或承诺 `hang_if_pass` | 不开放自动挂仓；不改 `paper_cycle.py` 或成交引擎；不顺手做移动端/导航/化石表 |

OP0k 与 F1 共用 trial 契约：`e837805` 不原样单独部署；F1 先补齐严格 N 对账与
run identity，再由主人复核是否连同 F1 一起白天 ff。移动端、化石表、watch 三 pane、
无关测试红灯留待 OP0n 后或 OP4；但 F1–F4 直接影响的类型和测试必须随片转绿。

## 6. OP1 — 卖方期权推荐页（新侧栏项「期权推荐」）

现有雷达页升级改造为推荐页（雷达 = 批量筛选 + 快照浏览，正是推荐页的底座）。

**策展宇宙**（约 40 只，「接股不后悔」原则，配置级落地）：

- 宽基：SPY、QQQ
- M7：AAPL、MSFT、NVDA、GOOGL、AMZN、META、TSLA
- 半导体/存储：SOXX、SMH + AVGO、AMD、TSM、MU、SNDK
- 软件：IGV + CRM、ORCL
- 消费：XLY、XLP + COST、KO、MCD
- 金融：XLF + JPM、GS、**BRK.B**
- 医药：XLV + LLY、UNH
- 能源：XLE + XOM、CVX

新 CSV `data/options_universe/curated_wheel.csv`（复用 `ticker,name,sector,exchange,source` schema，`source` 列标层级 `core_etf/m7/sector_leader/sector_etf`）；名单季度审、调整单独提交。

**评分（先硬门后排序，`a307b77` 现役合同）：**

- 硬门：标的池内 · OI≥100 · 价差≤5% mid · \|Δ\|∈0.15–0.35 · DTE∈5–60 ·
  DTE 窗口内无财报 · 期权中间价 `mid≥$0.05` · 物理 EV>0。covered call 必须有除息真值；
  `(ex_dividend_date=None, dividend_per_share=0.0)` 是数据源明确断言不分红，未知证据仍排除。
- 物理期望赔付：到期标的按对数正态分布，`σ=min(IV, HV)`（HV 缺失才用 IV），
  `μ=rf+ERP`，ERP 默认 4% 且由 Platform settings 配置。卖 put 用
  `E[max(K−S_T,0)]`，covered call 用 `E[max(S_T−K,0)]` 的闭式期望。
- `EV/股 = 外在价值 − 物理期望赔付`；`annualized_ev = EV/strike×365/DTE`；
  `recommendation_score = annualized_ev × 流动性因子`。字段
  `excess_annualized_ev = annualized_ev − rf` 仅作诊断，不是硬门或排序键。
- IVR 未满 30 个正式 session 时显示 `warming n/30`，不阻断推荐；非法 IVR 仍拒绝。
- 主表列：标的、策略、到期/DTE、执行价、权利金、年化毛收益、Delta、IVR、流动性、
  事件与详情动作；展开详情显示合约代码、历史综合分、POP≈1−\|Δ\|、%OTM、价差、
  OI、breakeven、50% 止盈价、21 DTE 管理日、超额年化 EV 与报价时间。

**数据流：** 策展 CSV → 财报 + yfinance 除息 + VIX 刷新 → Futu 扫描 → 硬门 +
物理 EV 评分 → `options_scans` generation JSONL + 原子 meta 指针 → 推荐页 Top 20；
机会账全部 `not_actionable` 只读。sample 不得进入正式财报、除息、VIX、IV history 或快照。

**调度决策：** HQA Hermes cron `hqa-options-collect` 以 Asia/Shanghai
`0 22 * * 1-6` 启动；周一至周五扫固定 34 只，周六先扫 34 只再把宽宇宙写到独立目录。
页面“立即更新今日推荐”调用同一套固定 34 只后台任务，202 立即返回；同一 flock 已运行
时返回 409。页面动作不创建第二调度器。

实现锚点：`radar.py`、`seller_score.py`、`screener.py`、`OptionsRadarView.tsx`。
OP1 开工时按 §8 做 Reddit 调研，多源一致才可调默认值。

## 7. OP2 — 卖方筛选器升级（保留侧栏，单标的自由查询定位）

与推荐页共用新评分核（外在价值年化、POP/EV、乘法流动性），保留用户自输标的 + 可调参数的定位；补财报/除息旗标列。不合并页面（按主人要求保留独立路由）。

## 8. OP3 — 买方期权助手升级（保留侧栏）

- spread 净成本硬门从 `≥0.9×宽度拒` 收紧到 `>0.5×宽度拒`（业界底线 R:R ≥ 1:1，30–40% 宽度更优）——`buy_side_strategy.py`
- LEAPS δ 窗从 0.65–0.85 收到 0.75–0.85（0.80 锚点）；补「剩余 <90 天必滚」提示
- `reward_risk` 暴露为排序键（字段已算）
- 核实并接通 vol 腿生产输入（外部评测称 ATM mid/IVR/HV 未进 `/api/options/buy-side/assistant` 路由、六因子实为四因子——施工先核实再修）
- 保留现有的主观 EV 标注与 demotion 决策树（这部分已符合诚实标准）

OP3 开工时按 §11 校验 spread 成本门与 LEAPS 参数。

## 9. OP4 — 改名与导航收敛（现役呈现）

- **改词：** tab「值班→今日」、侧栏「Hermes 工作台→Hermes 助手」、磁带「值班盯盘→今日盯盘」；现行文档前瞻性表述同步，历史收据不改写
- **当前侧栏（10 项）：** 研究流水线为 Hermes 助手、盯盘、晨报、策略与因子
  (`/collection`)；模拟交易为模拟账户；期权研究为期权筛选、期权推荐、买方期权；
  市场为 AI 新闻；系统为设置。实验室路由仍可深链，但不占主侧栏。
- **候选库边界：** `/library` 已占用为已验证候选库与唯一 digest-bound 启用模拟运行
  动作面，默认不在侧栏；策略/因子翻转卡属于 `/collection`。当前没有 `/reports`。
- **收敛：** 盯盘三别名路由 301 → `/watch?pane=`；持仓地图并入模拟账户 tab；
  `/hermes/tasks` 删除（空写端）、`/hermes/sessions` 并入聊天轨、results 保留深链；
  AI 新闻保留独立主导航；polymarket/factor-lab/backtest/experiments 留实验室二级。
- **下线：** `OfficialDesk.tsx`（死组件）、`/desk` 别名、`HermesInternalNav`、旧 `HermesTodayView` 栈、desk-preview（打样使命完成）；options-tools 冷冻（移出全部入口，路由暂留，后续切片再删）

## 10. OP5 — 两座桥

- **聊天→研究队列→回聊：** Hermes managed structured output 从论文/口述中提取
  note、executable formula/rule 与 ordered universe。缺项在同一聊天追问且 0 入队；
  充分材料以 session+material digest 幂等入唯一 research-only job，异步 projector
  把 queued/running/terminal 与 content-addressed evidence 回投原 session。成功只登记
  verified candidate，失败/outcome_unknown 为 0 candidate；不再另设草案卡、人闸或
  `hang_if_pass`。
- **Scene-B→账本：** CLI `verify-from-registered` 只接受已注册 paper 因子与严格
  content-addressed 双引擎收据，在一次 book 锁内先过 DSR 0.95、hung correlation
  0.7 与 1bp+5bp doubled-cost 闸，再幂等写 verified candidate。它不读 active
  mandate、不运行研究/周期、不分配现金、不自动 hang；仍只有 `/library` 的
  candidate-id + source-digest 点击可启用模拟运行。

## 11. 执行协议

- **新窗口执行，不续旧会话。** 从 `docs/README.md` → 本文指针链冷启动。
- **开工准入（Phase 0，任何切片之前）：** 核对 O1–O4 是否已收口交据（前任 §7/§10）、镜像 HEAD 与主 checkout 关系、live book 数字、`launchctl print com.aiquant.d34-paper-cycle` 的排程终态。对不上就停，报告后等主人。收据见 §12。
- **观察日冻结窗：** 每天 21:00–23:30 北京时间**禁止**镜像 fetch/ff 与任何 kickstart。白天部署不受限。
- **一片一 prompt、做完停：** 每片失败测试先行、收据齐全后本地提交。主人要求每两片交一次收据再等审核。
- **验证按因果链选取：** HQA 未改且 HQA 实际消费的跨仓契约未变时，不跑 HQA 全套；
  Platform 全套只在整批冻结、共享基础设施影响难以穷举或正式 release 时补一次，可后台跑。
  已有失败的全套只比较精确节点是否扩散，不得写成 PASS，也不得阻塞已由聚焦测试和
  真实行为证据闭合的单片验收。
- **停止条件：** 同一步失败两次停、单步 40 分钟停、任何要挂仓/开 mandate/推远端/改 DSR·去重·成本阈值的场景停。
- **片封口门槛（2026-08-22 起）：** 封口前以只读 checker 对**已提交 HEAD** 复核
  一遍；收据引用的行号/路径必须匹配 HEAD。数字类收据须带台账/运行锚点；
  代码态收据须带 file:line + 可复现命令。
- **失败也开收据：** launchd 周期/部署/扫描的非零退出或异常必须留一行收据
  （时间、错误码、恢复动作）。成功失败同等待遇；没记录的崩溃按没发生处理，
  也不许静默复发。
- **X/Reddit 调研（OP1 / OP3 开工时，带收据）：**
  - 卖方来源优先级：r/thetagang + r/Optionswheel（版主 ScottishTrader 的 wheel 指南帖）+ r/PMTraders；买方来源：r/options；波动率口径：r/VegaGang；**r/wallstreetbets 排除在方法论来源外**（只可当情绪参考并注明；买方彩票/梗文化，方法论价值≈0）。
  - **多来源一致才可调默认值**，单源观点只记录不采用；所有引用留链接进收据。
  - 调研结论与 2026-08-19 已有调研报告（21 来源）冲突时，以多源交叉为准并在收据中说明取舍。
  - 检索失败或来源不足时如实声明，用已有调研兜底，不硬编。

## 12. 顺序、验收与每片收口

顺序：OP0 全清 → OP0n F1 → F2 → F3 → F4 → 冻结复审 → OP1 → OP2 ∥ OP3 → OP4 → OP5。每片独立收据写进 §13。
每做完一片：neat-freak 至少改本文 + `docs/README.md`；若 NEXT、长期操作边界或跨仓
接口改变，同步两仓 `AGENTS.md` 与相关指南/架构。历史计划正文不追加「现已上线」，
但缺封存提示或现行指针错误时修正文件头；记忆仅在主人明文授权后写 ad-hoc 更正说明。

总验收：

- OP0 八处裂缝各有失败测试转绿的收据；机会账恢复摄入；单日 VIX 冲高必变 regime
- 推荐页显示策展宇宙 Top 20，含 as-of 与管理指引列；财报硬门生效（窗口内标的不出现）
- 筛选器、买方助手仍在侧栏且升级生效；spread 成本硬门 50% 有测试钉住
- 全站无「值班」字样残留（历史收据除外）；侧栏按 §9 当前 10 项；死组件/打样已下线
- 聊天缺项 0 job、充分材料 1 job/回原 session；`verify-from-registered` 产物必过
  DSR/相关性/成本三闸，二者均停 verified，只有 `/library` 可显式挂仓
- live book 状态只因主人动作或观察日变化；观察闭环全程不受影响

## 13. 收据

### 13.0 Phase 0 开工准入 + handoff（2026-08-19 11:39–11:50 +08）

**准入：通过。** 未 kickstart、未改镜像、未改阈值。

| 核项 | 现场 | 对照 |
|---|---|---|
| O1–O4 | 前任 §7 四片「已完成」+ §10.1–10.4 无正文收据 | 齐 |
| 平台主 checkout | `caa9930` `Run the paper-cycle agent from the release root.` ahead 53 | — |
| 部署镜像 | 同 commit `caa9930734a6ae405d2c361e482b0b1535bb5ead`，互为 ancestor | 对齐 |
| HQA | `d928124` `main` ahead 39 | 编排层，不要求与平台同 commit |
| live book | hung **1** / verified **1** / fossil **4** | 与 W3/O4 一致 |
| 已挂 | `artifact-d489583fb04bdc04` → `private-identifier-001` `status=hung` | 一致 |
| 未挂旧候选 | `artifact-a604ad9ad2792c32` `status=verified` | 只读，未挂 |
| 化石 | 4 条 `not_book_bound` / `stopped` | 一致 |
| safety | `live_trading_enabled=false` `paper_trading=true` `kill_switch=true` `paper_observation_enabled=true` `bind_address=127.0.0.1` | 红线有效 |
| paper-cycle | loaded；`state=not running`；`runs=1` last exit 0 | 排程见下 |
| 冻结窗 | 核时 11:39 CST，不在 21:00–23:30 | 白天可施工 |

排程（`launchctl print` + plist 一致，11 个 calendar descriptor）：

- Hour 6 Minute 15 × Weekday 2–6（周二–周六 06:15）
- Hour 22 Minute 25 × Weekday 1–6（周一–周六 22:25）
- 无周一 06:15，无周日

2026-08-19 06:15 **自然触发**（不是 kickstart）。镜像 log：

```
{"as_of": "2026-08-19T06:15:01.248938+08:00", "contract": "hqa.d34_paper_cycle/v1",
 "gate": {"live_trading_enabled": false, "paper_observation_enabled": true,
          "paper_trading": true, "research_factory_gate": "ignored_by_design"},
 "status": "ok",
 "trading": {"executions_blocked": 0, "executions_created": 1, "executions_filled": 0,
             "executions_processed": 0, "signals_generated": 1, "sleeves_checked": 1}}
```

诚实注记（不修、不手搓）：`hung-effect` 已报 `observation_day_count=1` /
`empty=false` / 2026-08-19 sleeve 0.0%；`observation-calendar` 仍报
`observation_day_count=0`、`recorded_nights` 含 2026-08-19 且 `pending` 仍含
2026-08-19。口径未对齐，等 22:25 成交窗；本系列不碰该路径。

handoff 落盘：本文；前任盖历史印；指针改 `docs/README.md`、`AGENTS.md`、
HQA 根 `README.md`；平台 `docs/INDEX.md` / `README_zh.md` 同步指向本文。
草稿 `2026-08-19-plan-OP-系列全项目迭代.md` 删除。

HQA `a522fe6`；平台 `ff30fd4`。均未推远端。镜像仍停在 `caa9930`（本步只改文档指针，不 ff）。

### 13.1 OP0a `min_score` 重标定（2026-08-19）

**红→绿：** 先加 `test_committed_signal_thresholds_are_bound_to_zero_hundred_score_model`
与 `test_load_signal_thresholds_refuses_min_score_above_declared_scale`，
对当时文件 `KeyError: scoring_model` / `AttributeError: EXPECTED_SCORING_MODEL`。
`test_new_scale_row_is_silent_at_legacy_150_and_fires_at_recalibrated_71` 在改阈值前
已能绿（比较器本身正确，坏的是文件里的 150）。

**标定：**

| | 旧 D-15 | 新 OP0a |
|---|---|---|
| 扫描 | 2026-07-07 n=686 | 部署镜像 2026-08-18 n=598（主 checkout 无此日文件） |
| 量表 | 评级+APR，p90≈145 p95=160 max=160 | `radar.compute_global_score` clip 0–100，p90=70.56 p95=73.49 max=85 |
| 阈值 | 150（≥150 通过 10.1%） | **71**（≥71 通过 9.36%，56 行） |
| 绑定 | 无模型版本 | `scoring_model=radar.global_score.seller_composite_v1` `score_scale=[0,100]` |

取 71 是分位数/通过率映射（旧 150 的 P(X<150)=0.899 → 新分位分 70.46；p90–p95 内插 71.54）。
73（新 p95，更静）记录为备选，本片不取。样本只有 1 个新分交易日。

**实现：** `hqa/config.py` 增加 `EXPECTED_SCORING_MODEL`；`load_signal_thresholds`
多返回 `scoring_model` / `score_scale` / `refused`；`min_score` 高于 scale 上沿则
`refuse_reason=min_score_above_score_scale` 并回落 collect。账本 `policy` 仍只有
`{min_score, min_iv_rank, sha256}`。

**核验：**

```
./.venv/bin/python -m pytest tests/test_config.py tests/test_signals.py \
  tests/test_signal_watchdog.py tests/test_opportunity_cli.py \
  tests/test_opportunities.py tests/test_opportunity_observations.py \
  tests/test_research_automation_runtime.py
# 143 passed in 2.44s
```

对部署 `2026-08-18.jsonl` 只读 `build_signal_records`：71 → 56 条；150 → 0 条。
**未写入** `opportunities/entries.jsonl`。

**诚实缺口（本片不修）：** 默认 `OPTIONS_SCAN_DIR` 仍指向主 checkout
`ai-quant-platform/data/options_scans`（最新仍是旧量表 08-13）。08-18 新量表只在
镜像树。阈值改完后，若 watchdog 仍读 checkout，机会账不会自动吃到 08-18。
该缺口由 §13.3 OP0a-2 关闭。

### 13.3 OP0a-2 镜像 scan-dir + 量表闸 + 08-18 补录（2026-08-19）

主人授权：做成不变量，赶在 2026-08-20 08:15 `hqa-full-9h-daily-close` 之前。

**红→绿：** `admit_scan_candidates` / `resolve_signal_thresholds` / 739 行旧量表
`sync-signals` → `status=refused` 先失败，再实现。

**不变量：**

- 默认 `OPTIONS_SCAN_DIR` = 镜像 `data/_runtime/agent-v02-work/ai-quant-platform/data/options_scans`
- policy `score_scale=[0,100]` 下：任一行 `global_score>100` → `scan_score_above_scale`；文件没有任何 `candidate.seller_score` → `scan_missing_scale_metadata`。整文件 0 条摄入。
- `EXPECTED_SCORING_MODEL` 缺 `score_scale` → `missing_score_scale`
- CLI `--min-score` 走 `resolve_signal_thresholds`，与文件同一闸
- watchdog 日志 `thresholds` 仍只有 `{min_score,min_iv_rank}`；并列 `scale_gate={refused,reason,...}`
- `signal_catchup` 拒收最新可读文件时**不**回落到更旧旧量表

```
./.venv/bin/python -m pytest tests/test_config.py tests/test_signals.py \
  tests/test_opportunity_cli.py tests/test_signal_watchdog.py \
  tests/test_research_automation_runtime.py tests/test_opportunities.py \
  tests/test_opportunity_observations.py
# 152 passed in 1.82s
```

现场：

```
sync-signals --date 2026-08-13 --scan-dir <checkout options_scans>
# status=refused refuse_reason=scan_score_above_scale
# candidate_count=739 signal_count=0

sync-signals --date 2026-08-18
# status=available candidate_count=598 signal_count=56
# 账 828 → 884；56 条 source.date=2026-08-18 全 not_actionable
# 再跑一次仍 884（幂等）
```

未碰 paper-cycle / sleeve。

### 13.4 OP0c VIX 短路 + 缓存年龄（2026-08-19）

**红→绿：** spot 35/45 与陈旧缓存测试先失败（Normal / 无 warning）。

- `compute_vix_regime`：密度判定后再与现价取更严一档。≥35 Elevated、≥45 Panic；密度 Panic 不被平静现价压回。
- `load_market_regime`：as-of 用 `run_date` 或纽约日；缓存超过 5 个交易日 → `Unknown` + `vix_cache_stale` 日志。空 CSV 仍 `None`。
- `refresh_vix_history` 的 `kept_existing` 在陈旧时加 `warning`，不删文件。

```
./ai-quant/bin/python -m pytest tests/test_options_market_regime.py \
  tests/test_options_data_refresh.py tests/test_cli_market_regime.py \
  tests/test_options_vix_data.py
# 与 OP0d 合计见 §13.5
```

不碰 paper-cycle / sleeve。

### 13.5 OP0d Market Sentiment 缺输入失败（2026-08-19）

**红→绿：** 零输入恒 `risk_on` / 空 POST 200。改为 kernel `ValueError("insufficient_inputs")`；
路由空 payload 试读本地 VIX 末收，仍无输入则 400 `insufficient_inputs`。
PCR / 广度 / 200dma 无诚实源，不编。按钮保留，不卸页。

现有四输入幸福路径保持。`_weighted` 未改（fear score 共用）。

### 13.2 OP0b 聊天欢迎语（2026-08-19）

**红→绿：** `HermesDeskChatRail.test.ts` 先断言旧谎不在、新句在；vitest 对
`派研究或挂仓写在同一条输入里…` 失败。再改 TSX。

| | 原文 | 现文 |
|---|---|---|
| zh | …派研究或挂仓写在同一条输入里，不必先填公式或股票池。 | …这条输入不能派研究或挂仓。派研究请走研究台，默认停在已验证候选；挂上须另下命令并绑候选 digest。 |
| en | Research or hang goes in this same box. No formula or universe first. | This box cannot dispatch or hang. Dispatch from the research bench; it stops at a verified candidate. Hang is a separate command bound to a candidate digest. |

```
cd src/frontend && npx vitest run components/hermes/desk/HermesDeskChatRail.test.ts
# Test Files  1 passed (1)  Tests  2 passed (2)
```

未 ff 镜像、未 `next build`。live `:3001` 仍是镜像旧 HTML，要部署另开口。
同族残留（本片不改）：`HermesDeskToday.tsx`、`OfficialDesk.tsx`、
`PaperStrategySleevesPanel.tsx`。

**部署（与 OP0a-2 合成，2026-08-19 15:37–15:38 +08）：** 镜像 `caa9930` → `e4233ee` ff-only。
`bash scripts/local_mac_stack.sh build` 一次成功 `BUILD_ID=BKN6hQq1_qnn376s1tj9H`
（此前 `_vr-7IFd0rRtbE0Efyvtq`）。`launchctl kickstart -k` 仅 frontend。
`GET /zh/hermes` HTML 含「这条输入不能派研究或挂仓」，旧谎不在。
paper-cycle 仍 `runs=1` last exit 0 / not running。

### 13.6 OP0i hung-effect 只计真实成交日（2026-08-19）

**红→绿：** `test_signal_day_without_fill_is_not_an_observation_day` 用今天
2026-08-19 信号日样本（`fill_notional=0`、execution `status=created`）钉住
`observation_day_count=0`。另钉 `filled=True` 即使 notional=0 也计入。

- `build_hung_sleeve_effect` `hung_sleeve_effect.py:47-48`：
  `filled is True` 或 `fill_notional>0` 才进 official。
- `marks_from_official_observations` `:213`：无官方 `filled` 状态则丢弃。
- 未改 `paper_cycle.py`、未改 sleeve 执行、未改 observation calendar 的
  「槽是否跑过」记录（06:15 信号仍可出现在 `recorded_nights`）。
- 部署前 live hung-effect：`observation_day_count=1` / `empty=false` /
  `2026-08-19` / `turnover=0.0`（把无成交信号日算成观察日）。
  日历：`observation_day_count=0`，`pending` 含 2026-08-19，
  `absent` 含 2026-08-18。

```
cd ${HOME}/programs/ai-quant-platform
./ai-quant/bin/python -m pytest tests/test_d34_hung_sleeve_effect.py \
  tests/test_d34_observation_calendar.py tests/test_api_paper_strategy_sleeves.py
# 与 §13.7/13.8 合计 73 passed
```

平台 commit `20079c3`。主人已知情：今晚 22:25 若成交，hung-effect 才出现
第 1 个观察日。

### 13.7 OP0f momentum honor short_window + 已挂描述注记（2026-08-19）

**选择 honor，不拒绝。** `short_window>1` 渲染 skip-N
`Ref($close,N)/Ref($close,N+window)-1`；`short_window==1` 仍是普通
`$close/Ref($close,window)-1` / `pct_change`。

- `qlib_expression` `research_driver.py:226-227`
- `render_factor_source` `:269`
- 已挂 `artifact-d489583fb04bdc04` 的 `objective` 不改写；
  `annotate_hung_momentum_candidates` `:188-206` 叠加 `description_note`：
  「主人已知情。本候选实际运行为普通 21 日动量」。
- `project_book` `assistant_remote.py:1062` 走叠加。历史收据不动。

```
./ai-quant/bin/python -m pytest tests/test_d34_research_driver.py \
  tests/test_assistant_remote.py::test_project_book_overlays_hung_momentum_correction_without_rewriting_objective
```

平台 commit `e937d9e`。

### 13.8 OP0e 预算计量失败告警（2026-08-19）

**红→绿：** 模块在、`spent==0` → `d34_budget_metering_failed`；
无模块不告警（无法计量 ≠ 伪造 0）。容器成功路径写进
`research_receipt.json` 与 docker payload；worker 再抄到
`outcome_document`（mandate/job 台账）。不伪造花费数字。

- `RDAgentCostMeter.metering_alert` `rdagent_qlib_runtime.py:309-313`
- `run_container_research` `:359`
- `D34CycleWorker` `worker.py:724-726`

```
./ai-quant/bin/python -m pytest \
  tests/test_d34_rdagent_qlib_runtime.py::test_cost_meter_flags_zero_acc_cost_increment_after_llm_path \
  tests/test_d34_cycle_worker.py::test_cycle_copies_budget_metering_failed_onto_job_outcome
```

平台 commit `ef187e9`。

OP0i+f+e 相关套件合计：

```
./ai-quant/bin/python -m pytest tests/test_d34_hung_sleeve_effect.py \
  tests/test_d34_observation_calendar.py tests/test_api_paper_strategy_sleeves.py \
  tests/test_d34_research_driver.py tests/test_d34_rdagent_qlib_runtime.py \
  tests/test_d34_cycle_worker.py::test_cycle_copies_budget_metering_failed_onto_job_outcome \
  tests/test_d34_cycle_worker.py::test_cycle_runs_futu_to_dual_engine_artifact_and_real_canary \
  tests/test_d34_cycle_worker.py::test_cycle_stops_at_verified_candidate_unless_owner_said_hang \
  tests/test_assistant_remote.py::test_project_book_overlays_hung_momentum_correction_without_rewriting_objective \
  tests/test_assistant_remote.py::test_dispatch_research_does_not_hang_or_invent_a_candidate
# 73 passed, 1 warning in 8.74s
```

`test_d34_cycle_worker.py` + `test_assistant_remote.py` 全文件：`53 passed in 4.28s`。

### 13.9 OP0m sortino/calmar 转述未落账（2026-08-19）

无运行产物锚点。检索：

| 位置 | 行数 | 2.055/2.554 或 3.135/2.856 | sortino/calmar 字段 |
|---|---|---|---|
| checkout `ai-quant-platform/data/trials/trials.jsonl` | 11 | 无 | 无 |
| 镜像 `data/trials/trials.jsonl` | 1 | 无 | 无 |
| 平台仓全文 | — | 无 | 仅 metrics 实现与测试，无数 |

按「无锚点=未发生」在 HQA `docs/README.md` 盖 **转述未落账**。
未改写 `2026-08-16-statistical-rigor.md` 历史行。

### 13.10 观察日首夜（2026-08-19 22:25，主人审核通过）

`com.aiquant.d34-paper-cycle` `runs=2` last exit 0。filled 1（NVDA）。
2026-08-20 00:19 live：hung-effect `observation_day_count=1` empty=false；
日历 `observation_day_count=1`，昨日「已入账」，`absent` 仍是 2026-08-18。
book hung 1 / verified 1 / fossil 4。未手搓。

### 13.11 OP0f-2 skip-1 可表达（2026-08-20）

**红→绿：** `short_window=0` 旧闸 `ge=1` 拒收。改为 default=0/`ge=0`；
momentum `skip>=1` 渲染 `Ref($close,N)/Ref($close,N+window)-1`。
`skip=1` → `Ref($close,1)/Ref($close,22)-1`；`skip=0` 普通动量。
`moving_average_spread` 显式 `short_window>=1`。
digest 绑定源码加载不走渲染器。LLM 提示：0=不跳，禁止用 1 当未设置。

```
./ai-quant/bin/python -m pytest tests/test_d34_research_driver.py \
  tests/test_d34_rdagent_qlib_runtime.py tests/test_d34_cycle_worker.py \
  tests/test_assistant_remote.py::test_d34_mean_reversion_artifact_hangs_as_cross_sectional \
  tests/test_assistant_remote.py::test_project_book_overlays_hung_momentum_correction_without_rewriting_objective
# 37 passed in 0.86s
```

平台 `7fc9e1e`。已挂候选仍是普通 21 日动量源码（digest 不重渲染）。

### 13.12 OP0g 财报日历 19→517（2026-08-20）

Nasdaq 45 日窗 ∩ top100 ≈ 19 行，不是空失败而是窗太窄。
`public`：Nasdaq 稀疏或 raise → yfinance 全宇宙；已有 ≥50 行且新结果不到一半则 kept_existing。
yfinance `Earnings Date` 现为 `list[date]`，旧解析得 None，已修。

| | 行数 |
|---|---|
| 刷新前 | 19 |
| 刷新后 `source=yfinance` | **517** |

```
./ai-quant/bin/python -m pytest tests/test_options_data_refresh.py tests/test_options_daily_scan_cli.py
# 16 passed in 1.49s
# yfinance 0.2.66 装进 checkout `ai-quant` venv（uv pip）；非 pyproject 主依赖
```

平台 `500c35b`。daily-task 财报刷新不再跟扫描 `--top 100`。

### 13.13 OP0h Settings 与侧栏对齐（2026-08-20）

实验室深页不再列出已在默认侧栏的期权筛选/雷达/买方/AI 新闻。
留下 `surfaces: []`：options-tools、polymarket、agent-studio、因子实验室、回测器、实验、策略。

```
cd src/frontend && npx vitest run lib/settingsLabLinks.test.ts
# Test Files  1 passed (1)  Tests  1 passed (1)
```

平台 `f24c9f7`。

### 13.14 OP0j 台账卫生（2026-08-20）

权威台账是**部署镜像** `data/trials/trials.jsonl`，不是 checkout。
镜像现有 1 行真实补录 `job-2275084d` / n=750 / `metadata.backfilled=true` + replay digest；
**未改写**该行（append-only）。后续 `persist_host_d34_experiment_trial` 带
`metadata.provenance`（`2cc37c8`）。

checkout 11 行是夹具：d34_experiment `job-12345678` n=3，
`< DSR_FAMILY_MIN_PERIODS=20`，**不进 DSR 家族**。另 4 行
`platform_backtest` n=72/154 也只在 checkout，不在镜像权威账。

### 13.15 OP0l 挂闸 2× 成本 fail-closed（2026-08-20）

turnover 缺失 → `cost_unmeasured_blocked`。主人本批复即闸语义变更授权。
2× 净收益仍为负 → `cost_sensitivity_failed`。

```
./ai-quant/bin/python -m pytest tests/test_assistant_remote.py
# 37 passed in 4.14s
```

平台 `ca529cd`。`hang_candidate` `assistant_remote.py:609-612`。

### 13.16 OP0k 落账强制性（2026-08-20）

凡回测形入口必 `append` trial 或显式 `skipped` tombstone。tombstone
`n_periods=0` / `sharpe=null`，**不进 DSR 家族**。
`reconcile_trial_coverage` 按 `metadata.run_id` 做 N(跑)=N(账)。

已接线：

- `run_backtest` / API backtest（原有 `platform_backtest`）
- `execute_research_request` / host d34 persist（原有）
- `run_experiment`：每个 combination 一行 `kind=experiment`
- `build_factor_lab_dashboard`：重算一行 tombstone
  `exploratory_dashboard_not_dsr_family`；缓存命中不写
- `build_reversal_momentum_replication`：有权益曲线则 trial，否则 tombstone
- timeseries + quasi prediction-market：有 ≥2 日收益则 trial，否则 tombstone

枚举锁：`BACKTEST_SHAPED_ENTRY_POINTS`。

```
.venv/bin/python -m pytest tests/test_op0k_trial_enforcement.py tests/test_research_trials.py tests/test_prediction_market_backtest_phase11.py -q
# 21 passed
```

平台待提交。未 ff 镜像。未碰 paper-cycle。OP0 全清，等审后再开 OP1。

### 13.17 晨报/06:15 核（部分，2026-08-20 00:19）

当时已过 22:25、未到 06:15。effect 与日历**同报 1**。
06:15 新信号与晨报 hung>0 导语等天亮后再记。

**部署（2026-08-20 01:03–01:10 +08）：** 镜像 `ef187e9` → `2cc37c8` ff-only。
`local_mac_stack.sh build` 一次成功。`kickstart -k` backend + frontend。
镜像 venv 装了 yfinance 0.2.66。未碰 paper-cycle（`runs=2` exit 0）。

| 核项 | 部署后 |
|---|---|
| hung-effect / 日历 | 同报 `observation_day_count=1` |
| earnings CSV | 518 行（头 + 517） |
| book | hung 1 / verified 1 / fossil 4；更正注记仍在 |
| safety | `live_trading_enabled=false` |


**部署（2026-08-19 18:28 +08，冻结窗前）：** 镜像 `a286f95` → `ef187e9` ff-only。
`launchctl kickstart -k` 仅 `com.aiquant.backend`。未 `next build`、未 kickstart frontend、
未碰 paper-cycle。

| 核项 | 部署后 |
|---|---|
| hung-effect | `observation_day_count=0` `empty=true` 「已挂 1 条 · 观察日 0 · 等第一个观察夜」 |
| 日历 | 仍 `observation_day_count=0`；`absent=2026-08-18`；`pending` 含 2026-08-19 |
| book | hung 1 / verified 1 / fossil 4；已挂候选 `description_note` 含「主人已知情…普通 21 日动量」；`objective` 未改 |
| paper-cycle | `runs=1` last exit 0 / not running |
| safety | `live_trading_enabled=false` |

### 13.18 OP0n-F1 DSR 家族（2026-08-20）

平台源码提交 `8f92f54`。本片只收口 DSR 家族与既有 OP0k trial 身份契约；未部署、
未重建 pinned D34 Docker 镜像，live 镜像仍为 `2cc37c8`。未碰 `paper_cycle.py`、
sleeve 生成/成交、live 账与既有成交；未开 mandate、未派研究、未挂新候选。

**RED → GREEN：** 失败测试先证明 D34 作业 4 个成功 experiment 只落 1 条宿主
trial、kurtosis 固定样本算成 `-3.64` 而非 `1.8`、extras/重复 run 仍可对账通过，
以及 API 既有 run identity 未贯通。修复后：

- 每个 experiment 完成即写 create-once、原子、digest-bound attempt receipt；完整循环
  再写绑定所有 attempt digest 的 final batch。容器在 2/4 中断只上卷已完成 2 条，
  完整循环后的后置失败仍上卷 4 条，不伪造未开始槽位。
- 宿主先验证文件、自摘要、job/request/universe/calendar、实际 return dates 与完整
  attempt census，再一次性 `append_many`；同身份同内容重放幂等，同身份异内容显式
  `trial_run_id_conflict`，批内任一冲突不会部分落账。
- plain unbiased kurtosis 修正；`reconcile_trial_coverage` 改为隔离批次上的严格多重集
  比较，missing / extras / 任一侧重复 run 都失败。
- backtest、experiment、factor-lab、replication、prediction-market 只贯通既有执行
  run identity；没有新增入口或治理层。

**聚焦验收与当次补充全套收据（历史事实，不是后续逐片模板）：**

```text
./.venv/bin/python -m pytest -q tests/test_d34_research_driver.py \
  tests/test_d34_rdagent_qlib_runtime.py tests/test_d34_cycle_worker.py \
  tests/test_research_trials.py tests/test_op0k_trial_enforcement.py \
  tests/test_api_backtest.py tests/test_api_replications.py \
  tests/test_api_prediction_market.py \
  tests/test_prediction_market_backtest_phase11.py \
  tests/test_prediction_market_timeseries_phase12.py
# 115 passed；exit 0

Hermes: ./.venv/bin/python -m pytest
# 2297 passed, 4 skipped；exit 0

Platform: ./.venv/bin/python -m pytest
# 3336 passed, 264 skipped, 8 xfailed, 9 failed
```

Platform 的 9 条失败与开工基线节点相同：1 条前后端 response type export、8 条
`paper_account_snapshot` stdout 捕获顺序问题；F1 聚焦路径无新增失败。变更源码 Ruff
通过，测试 import-order Ruff 通过，`git diff --check` 通过。独立复核 seal 为无 blocker；
中断测试使用 FakeDocker，未做真实 SIGKILL/OOM；JSONL 无跨进程锁/fsync，现行单 worker
边界不阻止本片。

**无正文验收收据：** 临时目录合成 4 个成功 experiment，首次落账 4、相同批次重放后
ledger 仍 4；严格 coverage 为 `n_runs=4 / n_ledger_rows=4 / passed=true`；篡改一条
return 后以 `d34_experiment_trials_digest_mismatch` 拒绝。

历史只读复算使用 Python 3.11 与原作业收据/绑定 Platform replay，不回填旧 trial，
不改 raw book：

| 候选 | 证据清单 SHA-256 | 成功/总实验 | n_trials | 重算 DSR | 状态处理 |
|---|---|---:|---:|---:|---|
| `artifact-d489583fb04bdc04` | `951d538efa546fb9e54c0f953cc314ca506d4911afd14b7c3c3b42810444092f` | 4/4 | 4 | `0.8403021662917018`，未过 0.95 | projection 追加复核注记；仍 `hung`，保留 `private-identifier-001` |
| `artifact-a604ad9ad2792c32` | `2fbe5eb539785bf2dcf7f02281baa963a20771365991f91160c1d3b052d6f123` | 7/9 | 7 | `0.8524735785356193`，未过 0.95 | projection 追加复核注记；仍 `verified`、无 sleeve |

只读前后 raw state 一致：`book.json`
`8e389c562dda6b7c943abd8b326172601e5b705459f8e4b702232ba28b1aedb6`；
`trials.jsonl` `66b08233b89dd75b44df085aba624656f0fb431b697e1f7b2f92dc508aef2c47`。
F1 到此停止等主人复核；下一片是 F2 效果与晨报，尚未启动。

### 13.19 OP0n-F2 效果与晨报（2026-08-20）

平台提交 `e30af59`，部署镜像已 ff 到同一提交。F2 只改报告链：从 committed
execution journal 的 `before/after sleeve + lots + fills` 重建每日 sleeve NAV，使用
同日 Futu QFQ close，成本只认真实 commission；`hung-effect` 成为桌面效果与晨报的
共同事实源。未改 `paper_cycle.py`、signal/execution 服务、live 账或既有成交。

**RED → GREEN：** 本片先后捕获并修正：

- `build_effect_from_storage` 不接历史价格、首夜把 `[私有金额省略] cash` 当权益；
- 晨报在 effect=`[私有金额省略]`、cash=`[私有金额省略]` 时仍印 `[私有金额省略]`；
- filled execution 缺 committed journal 时抛错或回退，而不是显式 unavailable；
- 篡改 journal `after_sleeve.cash` 仍被接受；相邻 journal/当前 canonical 状态未锚定；
- 两个 sleeve 首填日错开时，未首填 sleeve 的 seed cash 被漏掉并虚构约 `+100%`；
- UTC `created_at` 直接取日期会把上海 8/20 01:00 新挂 sleeve 倒灌进 8/19；
- 任意 provider/raw/重复 symbol-date 价格帧仍会被标成 `futu:qfq`；
- `commission=0` 会错误落到 `estimated_cost`；
- 晨报把 API error/count mismatch/缺价写成「尚未入账」，又一度把真正 0 日 empty
  写成「效果暂不可用」。

现行报告模块会校验 journal account/config 身份、fill 对 cash/quantity 的转换、相邻
状态链、latest canonical sleeve/lots、aware timestamp；价格只接受唯一的
`provider=futu / interval=1d / price_adjustment=qfq` 日线。真实 0 日才写「尚未入账」；
已有观察但接口/价格/状态不可用均写「效果暂不可用」。

**live 无正文收据：**

| 项 | 修复前 live | 修复后 live |
|---|---:|---:|
| sleeve cash | `[私有金额省略]` | 只作 cash，不再冒充权益 |
| 私人持仓与同日价格 | 具体标的、股数和金额未公开 | 市值按同日真实价格核算 |
| sleeve NAV | `[私有金额省略]` | **`[私有金额省略]`** |
| turnover | 修复前错误为零 | 修复后由真实 journal 计算；私人交易数值未公开 |
| commission drag | 修复前错误为零 | 修复后计入真实费用；私人交易数值未公开 |
| SPY | `null` | **`769.06`，available，首点 `0.00%`** |

真实 API：`observation_day_count=1`、`price_source=futu:qfq`、sleeve/SPY status 均
`available`。浏览器客户端「模拟」账显示 `sleeve NAV [私有金额省略] / SPY 0.00% /
换手 [私人交易数值省略] / 成本拖累 [私人费用率省略]`；`/zh/brief` 导语显示
「sleeve 市值 `[私有金额省略]`（当日观察 1 日 · [私人收益率省略]）」且不含 `[私有金额省略]`。

live 只读前后 7 个锚点逐位未变：book
`8e389c562dda6b7c943abd8b326172601e5b705459f8e4b702232ba28b1aedb6`；trial ledger
`66b08233b89dd75b44df085aba624656f0fb431b697e1f7b2f92dc508aef2c47`；sleeve、lots、
signals、executions、committed journal 也保持原 SHA-256。篡改临时 journal cash 的
无正文拒绝收据为 `sleeve_equity_status=unavailable /
reason=committed_effect_state_unavailable / turnover=null`。

8/15–8/18 已印刷 brief GET SHA-256 与开工前一致：

```text
2026-08-15 e75a074e5d51c3625b85e230c532aef94ea4e286e7a122bf9f0cecb679fa7e33
2026-08-16 f9b4bbd71940ce0db33b00cd0d9936a7facfcfbacff0a948b1fe47c7bc6927cf
2026-08-17 2e926b9aef2a72a252df11d4a5e90e00fdc6ac013efed198575e5e6e7d6c0c3b
2026-08-18 00ab866565dc83d6455b06210276a4e46919c76580507e978b7f9b42ac57be24
```

**验证：**

```text
F2 Python 聚焦：79 passed
F2 frontend 聚焦：3 files / 19 tests passed
Hermes 全套：2297 passed, 4 skipped
Platform JUnit：3637 tests / 9 failed / 272 skipped
Ruff / changed-file ESLint / git diff --check / generated API type check：passed
Next production build：31/31 static pages，build_ready=true
```

Platform 9 条失败仍是同一开工基线：1 条手写 `ObservationCalendarResponse` 导出、
8 条 `paper_account_snapshot` stdout 顺序问题；F2 无新增失败。独立 effect 与晨报复核
均最终 `SEALED/PASS`。

本轮主人复核后的准确解释是：`SEALED/PASS` 只指 effect/晨报的聚焦独立复核，直接
依据为 79 个 Python 聚焦测试、19 个前端聚焦测试、相关静态/build 检查，以及 live
API/页面与 7 个输入锚点只读不变。HQA 全套耗时 `324.782s`，但 F2 只改 Platform 且
HQA 没有该报告接口消费者，因此是当次附加健康快照，不是 F2 必要证据；Platform 全套
耗时 `479.819s`，只证明与 F1 相同的 9 个失败节点没有新增，不能称为「全套通过」。

**部署：** 镜像 `2cc37c8` → `e30af59` ff-only；D34 image
`d59775b4…` → `3fdb5b01…`，容器内已确认 F1 `experiment_trials_path` 与 F2
`sleeve_equity_status` 存在，`versions` 为 Python 3.11.15 / Qlib 0.9.7 / 原 pinned
upstream commits。仅 kickstart backend/frontend；二者 cwd 均为部署镜像。paper-cycle
仍 `runs=3 / not running / last exit 0`，未触发；D34 worker 仍 disabled，未派研究。

**F1 复核遗留继续保留：** d489/a604 历史 DSR 数字仍是「转述有 evidence hash、
仓库无独立重算产物」；F1 源码与新容器现已部署，但未制造真实研究作业做 E2E；桌面
仍可能显示候选旧 `dsr=0.9654/passed`，归 F4/桌面诚实；同 run identity 重试遇到不同
Qlib 收益会 fail-closed `trial_run_id_conflict`，不能当普通可重试作业；F1 顺带补严
OP0k 既有入口身份属于同一 trial 契约，不扩成 F2/F3。

F2 已于 2026-08-20 完成主人复核并收口。

### 13.20 OP0n-F3 挂仓账本（2026-08-20）

> **2026-08-20 源码复核修复：READY_FOR_REVIEW，不是 SEALED。** 下方
> `b4d795f` / `3a8fa22` 只保留为误封口史实；修复提交与部署镜像均为 `ed7efb9`。
> 新增机器门已证明 book 失败/中断 orphan 在绑定前保持非 RUNNING、真实 cycle 选择为 0；
> 所有 book RMW 共锁且 hang 锁序 account→sleeve→book；persisted raw partition/ledger
> 在 `PaperAccount` 构造前拒绝 canonical drift；资金、锁和预期持久化错误均 typed。
> F4/OP1 均未开始；F4 的合同/既有判卷测试冲突见本仓
> `artifacts/op0n-f4-op1/BLOCKED.md`。

平台功能提交为 `b4d795f`，文档收口后平台与部署镜像 HEAD 均为 `3a8fa22`。本片只改
assistant remote 的候选挂仓账户协议：
`hang_candidate` 通过 `build_paper_account_repository` 选择账户事实源，不再直接构造
`PaperAccountStorage`。新建/恢复挂仓在一个
`account_repository.mutation_lock → sleeve_storage.mutation_lock` 临界区内完成：锁内重读
book，先收敛当前候选的 exact lineage，再阻断其他未绑定的 `remote-hang` orphan，随后
才执行 DSR / 相关性 / 成本闸，并按
`pending sleeve → canonical account save → finalize sleeve → book binding` 落盘。

恢复只认相同 candidate、digest、`mandate_id=remote-hang`、account/config/factor/
universe/strategy/top_n/lookback 与唯一 allocation ledger；config 使用 sleeve 绑定的精确
version。只有 `fossil_reason=not_book_bound` 可以在合法 book-binding recovery 中清除，
preview/digest-less/其他 fossil 一律失败。canonical 缺账户返回
`paper_account_bootstrap_required`，数据库不可用失败可见，均不降级旁写文件账户。

**RED → GREEN：** 失败测试先后锁定并修正：

- canonical 正常挂仓仍写文件账户，PostgreSQL 找不到新 sleeve allocation；
- account save 明确未提交、提交后响应丢失、finalize 失败与 book save 失败不能 exactly-once
  收敛，重试会再次划拨；
- 两个相关候选并发通过锁外旧 book，曾实测产生 2 个 sleeve / 2 条 allocation；
- finalize 后、book binding 前的 GET 可把正式 sleeve 标成 `not_book_bound` fossil；
- recovery 曾可洗白非 `not_book_bound` fossil，或在可变相关性闸前无法认领既有 allocation；
- 两段临界区曾留下 book-failure orphan 与新挂仓之间的 TOCTOU。单一临界区版本的同一
  并发探针只留下 1 个 sleeve / 1 条 allocation，原候选随后恢复同一 sleeve。

**聚焦验证：** Python 3.11 最终源码上的 JUnit 原文为：

```text
remote/API non-PG: tests=45, failures=0, errors=0, skipped=0, time=5.076s
disposable PostgreSQL: tests=6, failures=0, errors=0, skipped=0, time=3.512s
Ruff F,E9,I,B: All checks passed!
git diff --check: passed
```

6 条 PostgreSQL 测试在每例独立创建并删除的 sibling database 上覆盖：正常 canonical
allocation 且无 file side-write、finalize fail-once、book fail-once、account commit 后响应
丢失、account commit 前失败，以及 canonical 缺账户。成功/拒绝无正文收据为：

```text
hqa.op0n_f3_canonical_hang_receipt/v1:
result=hung / reconciliation=in_sync / manual_cash=990000 / allocated_cash=10000 /
allocation_ledger_count=1 / pending=0 / final=1 / file_account_side_write=false

hqa.op0n_f3_canonical_hang_rejection/v1:
result=rejected / error_code=paper_account_bootstrap_required / book_status=verified /
pending=0 / final=0 / file_account_side_write=false
```

**live 只读对账：** PostgreSQL 连接强制
`default_transaction_read_only=on`，SQL 回显也是 `transaction_read_only=on`。对账前后文件与
canonical 哈希、`updated_at`、ledger count 均不变：

| 账 | global cash | manual cash | d489 cash | sleeve sum / gap | d489 allocation / fill |
|---|---:|---:|---:|---:|---:|
| 文件账 | `[私有金额省略]` | `[私有金额省略]` | `[私有金额省略]` | `[私有金额省略] / 0` | `1 / 0` |
| canonical | `[私有金额省略]` | `[私有金额省略]` | `[私有金额省略]` | `[私有金额省略] / [私有金额省略]` | `0 / 1` |

committed journal 固定了 partition gap 从约 `[私有金额省略]` 变为 `[私有金额省略]` 的发生点；canonical raw
等于 journal `after_account`，official sleeve/lots 也分别等于 journal after-state。只读
平衡推算的 manual cash 是 `[私有金额省略]`，但**没有执行该修账**。关键不变锚点：

```text
file account  fde250bcc9fd1335b6c541dfb05b8431a9921ab381f6d8d9fd5f8472722f23e0
canonical     6cdf3384dcfbe0e4fae3f85978a6554bcfbbc6fbab1150e34716109ae2002da3
sleeve.json   920d9d755447b5541aacdc4ec593497fd14c2181dc41c4eefc87953022100dec
lots.parquet  c663438f8e3c04f1bd98b6331221c97bdc6015c16cec56bdde07ef18f7da4891
journal       45c944025a1c7e6eb882866a345e3f8cc47730d5fa289029e5dd22b372c778f7
```

**部署与边界：** 镜像先 `e30af59 → b4d795f` ff-only 并只 kickstart backend，随后
docs-only ff 到 `3a8fa22`（无需再次重启）。backend PID `9178 → 39577`，cwd 为部署镜像且
`/api/health` 返回 `status=ok`。frontend 未重建/重启；D34 image 未变。paper-cycle 仍
`runs=3 / not running / last exit 0`，D34 worker 与 factor automation 仍未运行。未挂新
候选、未派研究、未 POST live、未迁移或修改正式库、未调用 pending recovery、未修 live
`$10k`、未改 `paper_cycle.py` 或 sleeve 成交路径。

前次“F3 到此停止、NEXT=F4”结论已由本节页首改判覆盖。

#### 13.20.1 F3 源码复核修复收据（2026-08-20）

平台/镜像提交 `ed7efb9`。新增状态协议：新 sleeve 以
`PAUSED + official_observation=false + book_binding_pending` 完成 pending、账户划拨与
finalize，只有 book binding 成功后才切 RUNNING。exact legacy orphan 进入恢复即先持久化
PAUSED，再检查 signal/execution/fill/lot/journal、初始/当前/canonical `$10,000` 与完整
lineage；preview/digest-less fossil 连续重试仍拒绝，不会取得 pending marker。

book RMW 使用同一跨进程锁：hang 为 account→sleeve→book，quarantine 为 sleeve→book，
dispatch/admission/job-reconcile 只拿 book。两种最后写顺序与三类 peer 双向并发均保留
request、candidate、job status 和 binding。

账户 repository 增加非变异 allocation-integrity 读：canonical 单次 SELECT 同取
`paper_accounts.raw` 与 materialized allocation ledger，在 Pydantic 重算 manual cash 前
检查 partition sum、raw ledger 和 materialized ledger。raw gap、两侧缺 event、raw 有
event 但 materialized 缺 event 都零写拒绝。

```text
assistant-remote/API non-PG: 75 passed / failures=0 / errors=0 / skipped=0
disposable PostgreSQL:       9 passed / failures=0 / errors=0 / skipped=0
paper-account repositories: 66 passed / failures=0 / errors=0 / skipped=0
Ruff F,E9,I,B: All checks passed!
git diff --check: passed
independent review: PASS / READY_FOR_REVIEW（非 SEALED）
```

无正文 orphan 收据：首次 `hang_book_persist_failed` 后 sleeve 为 PAUSED；真实 plan/cycle
均 `sleeves_checked=0 / signals=0 / executions=0`；重试恢复同一 sleeve ID，最终 RUNNING，
总 sleeve 数仍 1。无正文 raw-drift 收据：`paper_account_partition_invalid`，raw/manual/
ledger/sleeve tree hash 全不变，candidate 仍 verified，无 file account 旁写。

部署：镜像 `3a8fa22 → ed7efb9` ff-only；只 kickstart backend，PID `39577 → 64805`，
health `status=ok`、`live_trading_enabled=false`。paper-cycle 仍
`runs=3 / not running / last exit 0`，D34 worker/factor automation 未运行，frontend 未
build/restart。live canonical integrity 只读输出：cash `[私有金额省略]`、manual
`[私有金额省略]`、partition sum `[私有金额省略]`、status=`partition_invalid`、连续两次
raw hash 相同。未挂新候选、未派研究、未 POST live、未修账、未调用 recovery/cycle、
未迁移、未 push、未更新 Codex memory。

F3 repair 到此只报 READY_FOR_REVIEW。F4 入口现有冲突：任务要求删除/拒绝生产
`hang_if_pass` 且兼容字段恒 false，但既有
`test_dispatch_does_not_arm_worker_hang_if_pass` 要求 HTTP 200 与响应 true；同一任务又
禁止修改既有判卷测试。不得做测试环境特判。冲突未解除前 F4 与 OP1 停止。

#### 13.20.2 F3 通用 resume 绕过修复（2026-08-21）

主人源码复核发现：book-failure orphan 虽为 PAUSED，但通用
`PaperStrategySleeveService.resume_sleeve` / HTTP resume 可无条件改回 RUNNING。
平台提交/镜像 `10e3bce` 在任何状态写入前拒绝
`mandate_id=remote-hang + hang_activation_state=book_binding_pending`；service 与 HTTP
均返回 `remote_hang_binding_pending`，拒绝后真实 plan/run 仍
`sleeves_checked=0 / signals=0 / executions=0`，只有同 candidate 的 `hang_candidate`
重试能在 account→sleeve→book 锁内激活原 sleeve ID。

```text
assistant-remote/API non-PG: 76 passed / skipped=0
ordinary lifecycle + factor automation resume: 9 passed
Ruff F,E9,I,B / git diff --check: passed
independent review: READY_FOR_REVIEW（非 SEALED）
```

只改 service 与对应测试，未改 `paper_cycle.py`、成交算法或 live 数据。镜像 ff-only，
只 kickstart backend；没有调用/kickstart paper-cycle。

### 13.21 OP0n-F4 遥控诚实（2026-08-21）

主人明文授权把所有直接保护旧 `hang_if_pass` 快捷语义的既有测试迁移到撤销后的新合同。
平台提交/镜像 `33ed645`：HTTP request/response 兼容字段为 literal false，显式 true 在
assistant dispatch/intake 与 D34 owner research 均 422、enqueue/book 零写；CLI 删除
option；builder/worker 拒绝新 true；历史 normal/recovery true 只到 `candidate_ready`，
activator 调用数 0。前端删除 checkbox/state/payload/list marker/中英文承诺，独立
digest-bound hang 仍是唯一挂仓入口。

`apiClient` 只有 GET 可有界重试一次；非幂等 POST 的 5xx/断网/超时只发送 1 次并显示
`[outcome_unknown]`。`book_only` 写为 `recorded_not_queued`，页面显示“只入本地账、未入队”。
persisted `data_unavailable` 上卷为 CLI `calendar_ran=true/status=data_unavailable`、观察日历
`counts_as_observation_day=true/reason=signal_data_unavailable` 与 Hermes 明示警告；未改
`paper_cycle.py`。

```text
Python 9-file gate: 178 tests / failures=0 / errors=0 / skipped=9（F3 PG显式跳过）
Frontend: 4 files / 18 tests passed
Ruff / changed-file ESLint / git diff --check: passed
OpenAPI generated type: hang_if_pass=false literal；check:api-types passed
global type-check: 仅两个未改旧测试文件的既有 fixture 错误，无 F4 文件
independent review: CLEAN / READY_FOR_REVIEW（非 SEALED）
```

部署镜像 `10e3bce → 33ed645`，production build 一次成功、31/31 页面；只 kickstart
backend/frontend。只读 live smoke：旧“过了就挂/hang-if-pass”承诺不在 Hermes/paper
HTML；paper 页面有本地账/未入队文案；观察日历真实返回
`date=2026-08-20 / status=data_unavailable / counts_as_observation_day=true / label=已运行但信号数据不可用`。
paper-cycle 未调用或 kickstart，观察到的 runtime 状态仍为 `runs=1 / not running / last exit=1`。
未 POST live、未派研究、未挂仓、未开 mandate、未修账、未迁移、未 push、未更新 Codex
memory。F4 只报 READY_FOR_REVIEW；按主人连续施工授权，NEXT=OP1。

### 13.22 OP1 卖方期权推荐（2026-08-21）

有界调研收据 `artifacts/op0n-f4-op1/OP1_RESEARCH.md` 保留 8 个有效页面，
覆盖 r/Optionswheel、r/thetagang、r/PMTraders 与 Schwab/Fidelity/OIC/Treasury。
社区证据不足以修改已锁阈值；定价采用 U.S. Treasury 2026-08-20
3-month par yield `3.87%`（`risk_free_rate=0.0387`），使用值进快照/API。

平台提交/部署镜像 `dfcd6e9` 交付精确 34 个策展 ticker（含 Futu
真实 alias `BRK.B`）。对全量原始合约先做 OI、spread/mid、delta、DTE、
mid price、IV/IVR/行情时间、财报与 covered-call 除息/外在价值门，再按
expected-move EV、超额年化 EV 与 0–1 流动性因子全局排序，最多 20 条。
`non_positive_excess_ev` 是同一公式的金融一致性不变量：负 EV 若直接乘
0–1 流动性因子，较差流动性反而把分数推近 0 并排在前面；原硬门
阈值和评分式未改。

IV history 仅接受 Futu，每 ticker/run_date 最多一条，历史重复日读时去重；
sample 不能写正式 earnings/VIX/IV history。运行和周六 wide 共用同一 IV
authority 与同一 lock 域。covered call 在没有真实除息/股息证据时必须
排除，不用 null 伪装安全。

`options_recommendations/v1` 快照同时落 provider/as_of/status/risk-free/shortfall。
读取时用同一 evaluator 从 raw option + meta rate 复算所有派生字段；数值门、
顶层/嵌套 strategy/IVR/quote time、status/count 或派生值被篡改时，整份快照
fail-closed 为 unavailable。旧快照缺 v1 合同也不伪装成推荐。

正式页改为「期权推荐 / Options Recommendations」，显示快照自身
provider/as_of/availability/shortfall、`POP≈`、EV/share 与管理日期。页面不再提供
34 标的同步手工扫描：真扫描约 19 分钟，会超过 HTTP 180 秒并产生
`outcome_unknown`，因此只读已定时落盘的快照。HQA wrapper 源码实现工作日
策展34，周六先策展后公开宽宇宙到独立 `options_scans/wide`。本机 wrapper
已安装；既有 job `98f13cc7fa7b` 只把 cron 从 `0 23 * * 1-5` 改为
`0 23 * * 1-6`，ID/name/script/no-agent/deliver/workdir 与 7200 秒超时不变，
未手工执行任务。

```text
Platform Python focused: 164 tests / failures=0 / errors=0 / skipped=0
Frontend focused:        4 files / 23 tests passed
Phase13 Playwright:      5 passed
HQA wrapper/install:     4 passed
Production build:        31/31 pages
Ruff F,E9,I,B / changed ESLint / API generated types / diff-check: passed
independent model QA: no remaining model-code correctness blocker
independent code review: CLEAN / no remaining source blocker
```

全前端 Vitest 仍只有原基线 `design-tokens.test.ts` 1 个失败（期待旧
`#12110E`，源码为 `#0c0f13`）；global type-check 仍只有未改的
`HermesWorkbenchShell.test.tsx` children 与 `hermesArtifactShelf.test.ts` ledger_split
fixture 错误，没有 OP1 文件。

真 Futu 隔离扫描收据（未复制到 live）：

```text
run_date=2026-08-20 status=empty universe_size=34
scanned_tickers=34 failed_tickers=0 candidates=0 provider=futu
as_of=2026-07-02 09:30:00 risk_free_rate=0.0387 shortfall_count=20
JSONL sha256=e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
meta sha256=b147b12aa53087367034ed953366ddbba928e22d6ab1d454c988d6714811f785
```

0 条是诚实结果：最大缺口是唯一日 IVR 样本不足，34 标的 Futu 调用全部
完成且 `BRK.B` 真实通过 alias，没有 sample。隔离 API/页面真实显示
`SCAN EMPTY / Rows 0 / Scanned 34 / Failed 0 / FUTU` 与不足原因，不邀请
手工扫描。

部署镜像 ff-only 到 `dfcd6e9`，production build 31/31。为恢复栈安装了既有
OAuth proxy/connector LaunchAgent 并重启 backend/frontend；最终 status 为 DB、
Hermes、proxy、backend、frontend、connector 均 loaded/ready。live GET 对旧快照
返回 `legacy_snapshot_contract / unavailable / candidates=[]`；live 页面已是
「期权推荐」且无手工扫描文案。镜像受保护 CSV 在 ff/build/启动前后 hash
不变；`live_trading_enabled=false`，book 仍 verified/hung/fossil=`1/1/4`。本次未手工调用或
kickstart paper-cycle；收口期间 06:15 既有日历自然触发，终态为
`runs=2 / not running / last exit=0 / signals=1 / executions=0`，book/sleeve/safety 不变。

OP1 只报 **READY_FOR_REVIEW，不是 SEALED**。没有自动 NEXT；等主人审核，
不自行进入 OP2–OP5。

### 13.23 OP0p 密封批（2026-08-22，claude-code 会话施工）

**起因：** 08-21 外部复核（多 lens 只读 workflow）发现 DSR 挂闸三条缝：
① `reconcile_trial_coverage` 只在测试里跑、生产 persist 无调用；
② `run_platform_replay` 产出喂 DSR 的 daily_returns 却不在 OP0k 枚举；
③ 挂仓 recovery 分支静默复用陈旧 DSR/cost 章。另有 price_source 断言
未使用来源的标签缝。主人在同一会话明文授权恢复「过了就挂」为 digest
绑定的 request 级预授权（不空白委托、已挂策略不加闸）。

**P1 台账覆盖强制（平台 `bff165c`）：** `reconcile_trial_coverage` 新增
`scope_metadata` 作用域普查（`research/trials.py:404`）；worker 宿主 persist
落账后强制执行作用域内 N(跑)=N(账)，不一致即
`_D34WorkerValidationError("d34_experiment_trials_coverage_mismatch")`
（`d34/worker.py:204-216`），回执新含 `trial_coverage`。

**P2 replay 枚举豁免（平台 `bff165c`）：** `BACKTEST_SHAPED_EXEMPTIONS`
（`research/trials.py:42`）登记 `run_platform_replay`（重放 digest 绑定权重，
结果经宿主 worker 落账，再落即重复计数；CLI 手动重放是重算只读产物）；
缝审计测试钉住：任何实例化 `BacktestEngine` 的模块必须入 OP0k 枚举或豁免名单
（`test_op0k_trial_enforcement.py::test_every_backtest_engine_callsite_is_enumerated_or_exempted`）。

**P3 恢复分支章来源标签（平台 `00e2b89`）：** 新挂两章标
`recertified_at_hang=True`（`execution/assistant_remote.py:1083-1084`）；
恢复分支复用持久化旧章并标 False（`:1020/:1034`）；无持久副本的章当场现认
并标 True（`:1031/:1047`）。现实拓扑：cost 章与 `status=hung` 原子写入，
恢复分支的 cost 章只能现认，「双章皆旧」场景不可达，测试只钉可达语义。
已挂策略不加闸（主人指令）：恢复不重认证为阻塞，来源标签只读标注。

**P4 price_source 诚实标签（平台 `8911de3`）：** 标签跟随实际产出
（`d34/hung_sleeve_effect.py:661-669`：无 days→None / 无 lots→`none_needed` /
取到价→provider 标签 / 其他→`unavailable`）；`api/routes/paper.py:1482`
提供者构建失败不再断言 `futu:qfq`；committed-state 损坏路径标签为 None。

**P6 「过了就挂」恢复为 digest 绑定预授权（平台 `00e2b89`，主人 2026-08-21
明文授权，替代 F4 撤回语义）：**
> **2026-08-23 校准：本段只保留为 dated evidence。删除施工发生在 §13.24
> Stage1（P6 全量删除），但本说明 08-22 原写「已由 §13.24 的主人终态裁决覆盖」
> 系误记——§13.24 是施工批收据，当时并不存在该裁决。真正的主人授权是
> 2026-08-23 裁决：「我就是让整个删了，不需要，因为目标是全自动」（记录于
> §13.26，不留替代设计）。`hang_if_pass` / `hang_preauthorization` 已从生产、
> wire、book、worker 与 generated 合同删除；不得按本段继续实现或恢复。**

- 语义：预授权写在 request 记录上；只在该 request 谱系（job_key join）产出的
  候选经**标准三闸（DSR/去重/成本 fail-closed）**后于账本准入时触发；
  **一次性**（尝试前写 `hang_preauthorization` consumed 标记）；闸拒如实记
  outcome、不盲重试；worker/CLI 道仍永不 hang（job input 永远
  `hang_if_pass: false`）。
- 谱系修复：workspace `research_request.json` 新增 `job_key`
  （`d34/worker.py:801`）——此前准入侧拿不到 job_key，预授权无法 join。
- `load_book` 不再强制压 False（`assistant_remote.py:151-155` setdefault）；
  `run_preauthorized_hangs`（`assistant_remote.py:1444`）在
  `reconcile_remote_book`（`:1602`）admit 之后执行。
- 前端不恢复开关（OP4 范畴，另行决定）；平台 AGENTS.md「withdrawn」条款
  已改写为预授权语义。

**测试迁移记录（F4 旧契约 → 新契约，主人授权）：**
- `test_project_book_normalizes_legacy_hang_if_pass_to_false` →
  `test_project_book_preserves_stored_preauthorization_flag`
- `test_dispatch_research_compatibility_flag_is_always_false` →
  `test_dispatch_records_preauthorization_but_never_arms_worker_lane`
- `test_intake_with_formula_and_universe_asks_and_does_not_hang` → flag 透传断言
- `test_dispatch_does_not_arm_worker_hang_if_pass` →
  `test_dispatch_records_preauthorization_but_never_arms_worker`
- `test_intake_rejects_withdrawn_hang_if_pass_without_writing` →
  `test_intake_records_preauthorization_without_hanging`

```
./ai-quant/bin/python -m pytest tests/test_assistant_remote.py tests/test_api_assistant_remote.py \
  tests/test_d34_cycle_worker.py tests/test_op0k_trial_enforcement.py \
  tests/test_d34_hung_sleeve_effect.py tests/test_d34_observation_calendar.py \
  tests/test_research_trials.py tests/test_d34_rdagent_qlib_runtime.py \
  tests/test_d34_paper_cycle.py tests/test_d34_research_driver.py \
  tests/test_api_paper_strategy_sleeves.py tests/test_frontend_openapi_generation.py
# 233 passed, 9 skipped, 2 warnings in 26.72s
```
```
cd src/frontend && npx vitest run lib/apiClient.test.ts components/forms/AssistantRemotePanel.test.ts
# Test Files 2 passed (2)  Tests 9 passed (9)
```
- `api.generated.ts` 已按 `npm run generate:api-types` 重生成；
  `tsc --noEmit` 残留 7 个错误与平台 `dfcd6e9` 基线逐字一致（预存，非本批引入）。
- 部署边界：本批未 ff 镜像、未装/重载任何 LaunchAgent、未碰 live 库、
  未碰 paper_cycle 执行路径。**等主人审核 OP0p 与 OP1；不自行进入 OP2–OP5。**

### 13.24 Overnight Task0 / Stage1–3（2026-08-22）

> **READY_FOR_REVIEW，不是 SEALED，也未部署。** 本节是 §13.23 P6 的现行
> 接班点。施工只发生在两个 `codex/overnight-plan-*` worktree；Platform main、
> HQA main、部署镜像、live、数据库、cron 与正式账均未写。

**Task0 / OP1 复核：** OP1 repair `de2513f` 经 Model QA、Code Review 与 Evidence
三路只读复核后，以 `bc79c0f` 接入隔离 Platform 分支。真实 Futu 扫描、部署与
定时任务均未重放；本节只承接已冻结的源码/证据修复。

**Stage1 / OP0p 接班（Platform `f2b928e`）：**
- P1 对完整与中断 research 共用 scoped trial coverage；每个 attempt 必须落成功 trial
  或失败 tombstone，receipt 保留 exact run/trial IDs 与 coverage。
- P2 以精确 `module:function` 枚举 BacktestEngine 入口。
- P6 全量删除：旧 true 输入零写、legacy job 只到 candidate-ready、GET/book 纯读；
  `assistant-remote reconcile` 是显式写入口，`hang_candidate` 仍是独立命令。
- 原 12 文件门为 `239 passed / 9` 个既有 PG skips；独立 Code Reviewer CLEAN，
  Reality Checker 无 blocker。

**Stage2 / OP2 + OP3（Platform `a063a35`、`aec68d8`、`b726cdf`、`353196a`、
`d95695e`）：**
- OP2 保留自由 ticker、可调参数与独立路由，复用 OP1 的 EV×流动性、事件与管理字段；
  旧 OP1 v2 snapshot 投影保持兼容。
- OP3 的 spread 净成本 `>50% width` 拒绝、LEAPS δ 0.75–0.85、reward/risk 排序、
  `<90 DTE` 管理提示、同到期 ATM call+put mid、正式 IVR 与真实 OHLCV HV 已接通；
  public/API/CLI 不接受用户伪造 spot/IVR/HV，缺真值 fail closed。
- 交叉门为 `313` 个 Python 测试、`23` 个前端测试；Backend Reviewer 与 Model QA
  均 CLEAN。一次 RED 意外触发本机只读 Futu cache，已立即搬出 worktree并在
  `artifacts/overnight-plan/PROGRESS.md` 如实记录；没有下单或 live mutation。

**Stage3 / 聊天到候选库（Platform `b52d18c`；HQA `39ce7e4`）：**
1. 同一 Hermes Run 只接受 runtime command/session/run selectors 与
   `{note, formula, ordered universe}`。缺材料返回固定追问，Platform 调用数为 0；
   材料充分生成 canonical material digest 与
   `operation_id=sha256(command_id + material_digest)`。
2. 完整材料以 strict stdin JSON 进入 Platform；正文不进 argv。相同 operation
   即使 enqueue 成功后 book 回执丢失，也收敛为同一 job/request；真实 Postgres
   authority 在 active/emergency/budget 重验前先返回同键同输入 job。
3. D34 `worker-once` 只在 exact job 已写终态 receipt 后调用窄
   `reconcile_research_result`。成功登记一条 verified candidate，并把带
   `hermes_session_id` 的结构化 Platform result 投影回同一聊天；失败、拒绝、
   `outcome_unknown` 均不生成可激活资产。GET/book/request、页面打开与轮询零写。
4. `/library` 是唯一「启用模拟运行」产品动作面，只显示
   `verified + unbound + 64hex source_digest`。POST 必须携带
   `{candidate_id, expected_source_digest}`，走 owner/CSRF，并在锁前与
   account→sleeve→book 锁内再次 CAS。hermetic 主链证明 sleeve `0 → 1 → 1`，
   首次固定 `$10,000`，重复返回同一 sleeve。
5. OfficialDesk、Hermes Today 与 paper-trading remote panel 的 hang mutation 已删除，
   只保留去 `/library` 的链接；Platform result card 明确标源，不伪造成 Hermes message。

**Stage3 证据：** Platform 领域门 `107 passed / 9 deselected`；HQA 最终
workflow/intent/paper-research/install 组合门 `297 passed`（其中新合同直属
`43 passed`）；前端 `39 passed`；隔离 Playwright `2 passed`；3.11 OpenAPI 与
generated schema 一致，`check:api-types`、Ruff、ESLint、两仓 diff-check 通过；
隔离 worktree production build 成功并生成 `/library`。Frontend、HQA 与 Platform
backend 的独立只读复核最终均 CLEAN。全局 TypeScript 仍只有既有
`HermesWorkbenchShell` children 与 `hermesArtifactShelf` ledger_split 测试夹具红灯，
Stage3 文件无新增诊断。

**停止边界：** 本批只能报 READY_FOR_REVIEW；未证明真实 Hermes provider 能从任意
自然语言稳定抽取 formula/universe，也未运行真实 Docker/RD-Agent/Qlib/Futu/Postgres
E2E。没有 push、ff、build live、restart、kickstart、paper-cycle、research job、hang、
正式账修复或 migration。下一步由主人审核决定，不自行部署或进入 OP4/OP5。

### 13.25 Overnight repair + OP4/OP5（2026-08-23）

> **READY_FOR_REVIEW，不是 SEALED/PASS，也未部署。** 本节覆盖主人在
> `overnight-repair-op45` 两座具名 worktree 的最新裁决；§13.24 保留为前一批历史
> 收据，不再是 NEXT。

**提交：**

- Platform `94e2888`（Task0）、`fcdb56c`（OP1/2/3 修复）、`97c0065`
  （same-chat research + library hang）、`a560a83`（OP4）、`4cc6799`
  （OP5 registered-factor bridge）、`f11e78d`（accessibility closure）。
- HQA `58df059`（Task0）、`8caf370`（async same-chat handoff）、`b428ba1`
  （唯一研究链 + registered bridge）。

**Task1 / OP1–OP3：** 三模块共用版本化 `atm30_straddle_iv_v1`；underlying、腿与
ATM pair 绑定 exact ticker/session/quote；legacy IV history 排除；snapshot 重复 identity
整份拒绝且 watermark 只取 fresh eligible rows；OP2 周六 DTE、单次 vol bonus、signed
IV scenario、theta/Greek 字段与 OP3 target/scenario 422 已闭合。Model QA 最终 CLEAN。

**Task2 / 聊天闭环：** research-only worker/template 未安装；worker/projector 写
queued/running/terminal，GET/book/request/evidence 零写；session+material 跨 command
幂等，terminal bundle/registry response-loss 可恢复；证据精确绑定 job input、factor、
Qlib/Platform inner receipts、comparison、cost 与 registry。只有 `/library` 有 hang POST，
generic transport loss 为单次 `outcome_unknown`。Browser→FastAPI→临时 file account
证明 `$10,000` sleeve `0→1→1`，Futu 仅在 hang 测量窗内为 0。

**Task3 / OP4：** 默认桌面严格 8 项；三 watch alias 的 bare/en/zh 共 9 条均为 301；
Position Map 并入 `/paper-trading?view=map` 并保留 inner tab query；sessions list 并入
聊天，detail/results/approvals 留深链；AI News 进 Settings lab、Options Tools 路由留存
但无入口；OfficialDesk、desk/preview、tasks/session index 与旧 HermesToday 栈删除。
production build 24/24，隔离 OP4 browser 12 passed，review CLEAN。

**Task4 / revised OP5：** `chat-research` 是唯一自然语言研究产品链；旧
prepare-intent/two-Attempt/Gate 1–3 不再由现行 skill/wrapper 广告或调用。显式
`verify-from-registered` 严格重算注册源码、typed 双引擎收据与 comparison，在唯一
book save 前过 DSR/相关性/成本闸，9 个反向/幂等节点通过；verify 后 sleeve=0，只有
后续 digest-bound hang 才 `0→1→1`。workflow/backend 复核 CLEAN。

**最终门：** Platform assistant/API/Scene-B `123 passed / 9 deselected`；HQA exact
六文件 `293 passed`；OpenAPI generation/check 与 production build 通过；前端完整
Vitest 605/606，唯一红灯仍是开工前 `design-tokens` 旧色值期待；最终隔离 browser
批次 15/16，唯一失败是命令参数被 npm 吞掉后实际 6 workers 导致 fullstack 超时，
同节点按正确 `npx ... --workers=1` 立即 `1 passed`。Task-owned Ruff/ESLint 与两仓
diff-check 绿；HQA 全文件 Ruff 仍只有开工前 `test_paper_research_cli.py` 的 B007。
Accessibility 终审发现的 pending live-status 与 44px target 两点已补测修复：15 个
聚焦 Vitest、5 个单 worker browser（含实际尺寸）通过，复核 CLEAN；未跑 VoiceOver。

**未覆盖/边界：** 没有验证真实 Hermes provider 对任意自由文本的抽取质量，没有跑
真实 Futu/Docker/RD-Agent/Qlib/Postgres、研究作业、hang、paper-cycle、migration、
cron/LaunchAgent、live build/restart；没有 push、ff 或部署。canonical `[私有金额省略]`
裂口仍只读不修。主人审核前无自动 NEXT。

### 13.26 F1–F7 修复批 + 「过了就挂」删除授权校准（2026-08-23）

> **READY_FOR_REVIEW，不是 SEALED/PASS，也未部署。** 本节记录主人 2026-08-23
> 裁决、F1–F7 修复与行为化全面测试。

**主人裁决（逐字）：** 「我就是让整个删了，不需要，因为目标是全自动」——
`hang_if_pass` / `hang_preauthorization` 不恢复、不留替代设计。§13.23 的 P6
接班说明原写「已由 §13.24 的主人终态裁决覆盖」系 08-22 误记（§13.24 是施工批
收据，当时该裁决尚不存在）；真正的授权即本裁决，已在 §13.23 段内就地勘误，
README 08-22 段同步校准。

**F1–F7 结果与提交：**

- F1 digest 宿主/容器一致：Platform `3168630`。宿主 side 用 model_construct
  重现容器边界 digest；行为测试在 `tests/test_d34_research_request_boundary.py`，
  Docker fake 跑真 model_validate 边界。
- F2 iv_history 迁移：结论为**不写代码**。legacy 单合约 IV 与
  `atm30_straddle_iv_v1` 是两种量纲，迁移即伪标注；legacy 123 只历史留盘但
  不计入新量表；新量表待部署后从零累积，跨 min_samples=30 约需 30 个美股
  交易日。README 旧句「约 24/30」已校准为实测（AAPL 14 / NVDA 13 个唯一
  run_date，2026-07-27…08-22；crontab 实测为空，累积处于暂停）。
- F3 CLI/LaunchAgent 地雷：Platform `1b15660`。research-only worker 安装器，
  退役 `com.aiquant.d34-worker` 并把旧 plist 归档到
  `data/_runtime/launchd-retired/`；env 须 regular/owner-only/600，每次调用
  ≤1 个已排队 owner 研究 job，不碰 paper/canary/cycle。**未 load。**
- F4 崩溃收据：Platform `c952b86`。paper-cycle runner 在崩溃/配置错/信号时
  必落失败收据；bash 前台子进程会推迟 trap，信号响应包装已改为
  background+wait。
- F5 Futu stale gate：Platform `a722ed2`。screener 评级侧补硬拒：
  `quote_stale` ∈ HARD_FAILURES → Avoid、默认隐藏、计入
  rejected_count/rejection_summary；推荐路径此前已硬拒，本补 rating 漏洞。
- F6 collect 调度：HQA `136343e`。options-collect LaunchAgent 模板+安装器
  （QS_LAUNCHCTL_BIN/QS_PLUTIL_BIN、umask 077、mktemp+trap、plutil -lint、
  bootout||true→bootstrap）。**未 load（主人动作）。**
- F7 文档口径：README 三处（IVR 校准、08-22 引用勘误、本批段落）、§13.23
  段内勘误、本节。

**行为化验证（主人指令：不看字段存在，看实际生效与后果）：** 两仓全量套件
重跑并做基线归因。

- HQA 全量：2345 tests / 0 failures / 4 skipped（274.9s）。
- Platform 初跑 19 failures，经基线树（`7400379`，独立 worktree+PYTHONPATH）
  归因：**0 个来自本批**。三分类：
  - 本批顺手修复 2 组：scripts/README 索引缺两个新脚本（×1）；
    test_d34_paper_cycle_cli 的 monkeypatch 未随 08-22 批 cli.py 删除
    PostgresMandateAuthority 导入而降级（×5，改 raising=False 保留警戒）。
  - 环境性 3 个（不修）：uv 建 .venv 必为 symlink 与断言冲突；2 个生产门
    runner 钉 python 3.11 而 worktree venv 是 3.12。
  - 真漂移 3 个（Platform `9ad5f83` 修复）：evidence 路由补
    `RemoteResearchEvidenceResponse` response_model 并按仓库管线重生成
    api.generated.ts；api.ts 补 `ObservationCalendarResponse`/
    `ObservationYesterdayPayload` 导出；position-map 测试改指 OP4 并页后的
    `components/position-map/PositionMapPageContent.tsx`。
  - test_paper_account_snapshot ×8 排序 flake **根因已定位并修复**
    （同在 `9ad5f83`）：futu SDK 将 FTConsoleLog 置 non-propagating，pytest
    `catching_logs` 遂把报告 handler 挂到该 logger；cli.py 两处 JSON stdout
    卫语句对所有 handler 无差别 `setStream(sys.__stderr__)`，把 pytest 的
    StringIO 换成真 stderr，teardown `getvalue()` 爆炸。修复为只 retarget
    stream 恰为当前 `sys.stdout` 的 handler（即 futu 自家 console handler）。
    污染者确证为 test_d34_paper_cycle.py：修复前 `d34_paper_cycle +
    paper_account_snapshot` 组合精确复现 9/19 失败，修复后 19/19 绿；新增
    外来 handler 回归测试。
- Platform 最终全量：**3986 tests / 3 failures（全为上述环境性）/ 283
  skipped / 296s**，失败数 11→3 全因 flake 修复；skipped 与上轮持平，
  用例数 +1 为新回归测试。
- 聚焦回归：6 个受影响文件 143/0/9s；ESLint（api.ts、api.generated.ts）与
  Ruff（五个 Python 文件）绿。
- 已知不修：前端 `tsc --noEmit` 7 错（hermes 测试夹具与类型漂移，HEAD 处即
  有，经 stash 归因与本批无关）；§13.25 的 design-tokens Vitest 旧红。

**事实补记（5 生产者）：** d34 research-only 入队有 5 条活路径——
POST /api/assistant/remote/research + CLI research（chat-gate）、/dispatch、
/intake、/api/hermes/research/requests、CLI intake。只有 chat-gate 附
operation_id/material_digest/session ids；worker 对其余四条 fail-closed 拒
（`d34_job_not_owner_requested`）。1 条可跑、4 条死端仍在线——记录为事实，
本批未动。

**边界：** 未 push、未 ff 镜像、未部署、未重启、未 load 任何 LaunchAgent
（F3/F6 两个安装器就绪，等主人显式执行）；canonical `[私有金额省略]` 裂口仍只读；
观察饥饿（min_order_value/top_n）不在本批，需另行授权；主 checkout 的
README 旧 IVR 句与 §13.23 旧引用随合并自愈。

### 13.27 Retirement + unique research chain final repair（2026-08-23）

> **READY_FOR_REVIEW，不是 SEALED/PASS，也未部署。** 本节是两个
> `overnight-repair-op45` 具名 worktree 的当前接班点；§13.25–13.26 保留为
> 前序 dated receipts，不再提供 commit/test 终态。

**提交链：**

- Platform：Task0 `0bddddf` → Task1 `417be6d` → Task2 `97f4d69` →
  Task3 `ac3f8b7` → Task4 `c9cd43b`。
- HQA：Task0 `486465d` → Task1 `320ed2a` → Task2 `582e2a9` →
  Task4 `8b36afc`。

**Task1 / options correctness：** OP1/OP2/OP3 共用版本化
`atm30_straddle_iv_v1`；quote/session/underlying/leg identity、full-source
duplicate rejection、fresh watermark、Saturday DTE、single vol bonus、signed
IV scenario、theta/Greek 字段与 public 422 已闭合。最终 12-file gate 为
`221 passed`，specialized Model QA 的五项窄复核为 CLEAN。

**Task2 / durable same-chat chain：** migration 034 只作为未应用的 forward
source，使用固定 `local-paper-research-v1` resource envelope；新研究不再以 active
mandate 或 emergency-stop 作人工授权。唯一 research worker 每次先投影，再 lease
至多一条 exact job；HQA/model/Futu/Docker 配置校验均在 lease 后，固定 lease/timeout
为 7200 秒。terminal bundle、raw Qlib/Platform receipt、registry、cycle、failure
manifest 与 book projection 绑定同一 job/run/input；GET book/request/evidence 零写。
三项 reviewer 原 blocker 复核均 CLEAN。Platform 聚焦门为
`183 passed, 9 deselected`，HQA 当前产品门为 `207 passed`。

**Task3 / OP4：** 当前树默认桌面严格 8 项；watch aliases、Position Map、sessions
与 deep links 均按 locked 301/owner contract；dead desk/preview/tasks surfaces 缺席。
当前 Vitest 为 `18 passed`，隔离 browser 为 `9 passed`。Task3 代码来自 clean
candidate base，本轮用 `ac3f8b7` 独立提交当前树验证收据，没有伪造重复实现 diff。

**Task4 / revised OP5：** same-chat 是唯一自然语言研究入口。显式
`verify-from-registered` 只支持两个与 exact `_compute_values` source digest 绑定的
formal adapters；factor identity 同时绑定 factor id、源码、adapter digest 与 Qlib
expression。Platform 在当前 NYSE session 下生成 canonical snapshot、raw Qlib receipt
和 raw Platform replay receipt，再重算 comparison、DSR 0.95、相关性 0.7 与
1bp+5bp doubled-cost gate；JSON bool/coercible numerics、swapped factor/source/job/run
在候选写入前拒绝。成功仍停在 verified；只有 `/library` 点击才可固定 `$10,000`
`0→1→1`，绝无自动 hang。

**最终门：** frontend full Vitest `93 files / 535 tests passed`；TypeScript、changed
ESLint、OpenAPI generation/check 通过；production build 编译、类型检查并生成
`23/23` static pages。正确的 `npx ... --workers=1 --trace=on` 隔离 browser 批次为
`17 passed (24.7s)`；JUnit 共 17 testcase，SHA-256
`662cf2c88a939ba02f658b8834c39b78144eaf323a5b27463f818ce563300e5a`，并保留
17 个本地 trace。该批包含真实 Browser→FastAPI→临时 file account/sleeve
`0→1→1`、唯一 `$10,000` allocation、Futu sentinel 0、390px focus/inert、book 503
单次 GET、OP4 redirects/navigation。

**已知边界：** HQA 全套仍精确为 `test_hermes_compatibility.py` 的 canonical
Platform contract-manifest drift：`27 failed, 94 deselected`；主人要求 canonical
split 只读，本批未改。隔离 browser 的 readiness 旁路仍会记录既有
`health.py` `candidate_admission_id` fixture KeyError，但 17 条目标 journey 全绿，
没有添加 fallback 或测试特判。未执行真实 provider、Futu、Docker/RD-Agent/Qlib、
PostgreSQL、research、hang、paper-cycle、migration、installer、LaunchAgent、deploy、
restart、ff 或 push；主人审核前无自动 NEXT。

### 13.28 Final narrow repair（2026-08-24）

> **READY_FOR_REVIEW，不是 SEALED/PASS，也未部署。** 本节替代 §13.27 的
> 当前接班结论；§13.27 保留为修复前 dated receipt。

**功能提交：** Platform `8b7463e`；HQA `818f0c3`。没有 push、deploy、ff、
restart、LaunchAgent、正式 migration、真实 provider/research/hang/paper-cycle 动作。

**修复映射：** OP1 snapshot symbol 与 expiry/type/strike exact 绑定；debit vertical
scenario value/PnL 受真实宽度与 debit 边界约束并上卷 reliability；buy-side DTE 只读
服务端 session；future/missing/invalid option quote 默认零候选；OP1/2/3 IVR 都按同一
`as_of_session` 截断未来历史。Health/workspace 删除 retired candidate 字段；SSE
`resync_required` 只发一帧并结束，未恢复 Gate projection。Registered candidate identity
绑定 exact evidence job；HQA `missing_fields` 按集合验证并以固定顺序追问；390px drawer
声明式管理 inert/dialog、Escape、焦点圈与跨路由清理。已删旧 policy/runbook 及当前
悬空引用；保留的 conversation intent、process-group timeout 与 manifest 测试已迁移。

**物理链：** disposable loopback PostgreSQL 在空 sibling DB 上应用 001–033，并将
034 重放两次；临时 HOME 真实安装 physical HQA wrapper。真实 wrapper →
`PostgresJobAuthority` exactly 1 job → 真实 worker/Registry（仅外部 Futu/Qlib/replay
为 hermetic boundary）→ terminal succeeded → exactly 1 verified candidate；不同
command/run 重放仍 1 job/1 candidate、0 sleeve。结果：`1 passed in 3.68s`。

**最终机器门：** Platform Python 3.11 全量 `3314 passed, 230 skipped, 8 xfailed`；
HQA 全量 `1870 passed, 3 skipped`；前端全量 `93 files / 535 tests passed`；production
build `23/23`；OpenAPI generated SHA 重生成一致且 `check:api-types` 通过；隔离 fixture
Playwright `7 passed`，真实 Browser→FastAPI→临时 file account `1 passed`，证明
`0→1→1`、唯一 `$10,000`、Futu sentinel 0。独立窄复核曾报 4 项：HQA health
consumer、resync 连发、3 个悬空文档引用、旧收据；前三项分别以 compatibility
`122 passed`、SSE/schema `14 passed` 和 `rg` 清零闭合，本节完成收据同步。按主人要求
不再开启第二轮复核或新治理工程；无自动 NEXT，等主人审核。

### 13.29 Kimi 中断续接与最终审计修复（2026-08-24）

> **READY_FOR_REVIEW，不是 SEALED/PASS，也未部署。** 本节替代 §13.28 的
> 当前接班结论；§13.28 保留为修复前 dated receipt。Platform 当前功能 HEAD 为
> `b94be32`，HQA 产品代码 HEAD 仍为 `818f0c3`；本轮 HQA 只有文档收据。

**续接事实：** Kimi Code 的本地 session
`session_private-identifier-030` 在平台侧完成并提交后，于 HQA
收据任务启动时因额度错误中断；没有遗留未保存代码。其平台提交真实 ancestry 为
`42a82c0 → 17c2459 → 8724298 → 66070ee → 26eeaf3`。本轮从该 clean 中断点继续，
没有重做已完成工作。

**审查与修复：** `66070ee` 的 OP2 symbol/expiry/type/strike/underlying
fail-closed 校验经独立反例复核成立，AAPL、BRK.B、6/8 位日期及正式 Futu normalized
row 均未误杀。其余结论级缺口统一由 Platform `b94be32` 闭合：

- migration 034 撤回对固定 resource-envelope policy 表的 runtime `UPDATE`；enqueue
  改用事务级 advisory lock 串行化，唯一索引继续作最终一致性约束。真实受限角色仍能
  enqueue/replay/list，但 `has_table_privilege(..., 'UPDATE')=false`，直接 UPDATE 报
  `InsufficientPrivilege`。这不是用户授权或审批门。
- `/en/hermes` 的 Today/Research/Paper 正文、盯盘、状态、观察日、候选、化石、效果、
  错误与无障碍标签全部走现有 locale；`/zh` 原中文保留。严格浏览器门同时抓
  console/pageerror/requestfailed/未登记 4xx/5xx，只允许测试显式制造的精确失败。
- 收紧错误门后真实暴露单根 Futu 历史令行情 SVG 坐标为 `NaN`；`walkSeries` 的 0/1
  根语义已补齐并回归。Recent chats 仍走真实 client Link，跨路由 inert/focus 清理未用
  direct navigation 弱化。
- 旧 `docs/guides/d34-workbench.md` 已物理删除，当前 README/INDEX/OVERVIEW/AGENTS
  不再链接或指导重建 Mandate/canary 产品。内部 `d34` namespace、历史迁移证据与真实
  `com.aiquant.d34-paper-cycle` label 保留，因为它们分别是双引擎内部实现、史实与已挂
  策略每日运行机制，不是旧产品入口。

**本轮聚焦机器门（最终代码）：**

- options 六文件：`167 passed, 1 warning in 3.10s`；
- migration 034 restricted-role disposable PostgreSQL：`2 passed in 4.32s`；
- job-authority unit：`4 passed`；Python Ruff check/format 与 diff-check 通过；
- frontend full Vitest：`94 files / 539 tests passed`；TypeScript 与 scoped ESLint
  exit 0；production build 编译/类型检查并生成 `23/23` static pages；
- isolated single-worker Playwright：`7 passed (11.4s)`；JUnit
  `artifacts/overnight-repair-op45/playwright-final.xml`，SHA-256
  `fcc65545615ccdab8d661f83dd4cafd90acd02969ac5dc332d569fbcc1708e59`。

本轮没有重跑 Platform/HQA 全套；§13.28 的 Platform `3314` / HQA `1870` 只是
`8b7463e`/`818f0c3` 时代冻结证据，不重新宣称为 `b94be32` 的全套结果。当前结论只由
上述与改动因果直接相连的真实行为门支持。

**产品边界：** 没有恢复 `hang_if_pass`、preauthorization、Mandate、Gate 1–3
自然语言链或自动挂仓。聊天材料充分时自动跑到 verified 并回原会话；是否启用模拟运行仍
由用户在 `/library` 选择，固定 `$10,000` 且 digest-bound。未执行 live/runtime/
正式数据库/provider/research/hang/paper-cycle、migration apply、installer、LaunchAgent、
deploy/restart/ff/push；canonical `[私有金额省略]` 裂口仍只读未修。没有自动 NEXT，等待主人
决定是否把两座 worktree 集成与部署。

### 13.30 Main integration + 034 operator stop（2026-08-25）

> **SOURCE INTEGRATED / DEPLOYMENT BLOCKED。** 两仓 main 已 ff-only 接入审核 tip；
> 正式 migration、镜像部署、restart 与 research worker 安装均未执行。

> **OWNER CORRECTION（2026-08-25）：** `would_apply` 是静态 allowlist execution
> plan，不是 pending migration。该假 blocker 已撤销；实际续跑结果见 §13.31。

- Platform `main`: `00e2b89 → 50256a9`；HQA `main`: `0f8e10d → 6f6bbd5`。
  HQA 受保护 `.understand-anything/.understandignore` SHA 未变。
- Task1 门：HQA 四文件 277 collected、100%、一项 skip、零失败；Platform job
  authority `4 passed`；disposable-PG physical gate `2 passed`；Vitest
  `94 files / 539 tests`；source production build `23/23` 后 type-check exit 0。
- Task0 baseline：镜像仍 `dfcd6e9` 且只两份受保护 CSV dirty；核心服务 ready；
  live=false、kill=true、paper observation=true；book verified/hung/fossil=`1/1/4`；
  jobs=`8`/active=`0`、sleeves=`5`、orders=`0`、positions=`6`。
- 正式库 exact through 033 且完全缺 034。当前 migrate CLI 没有 migration
  journal/pending 判定，dry-plan 无论 catalog 是否已应用都会打印
  `would_apply=034_local_research_resource_envelope.sql`，因此任务要求的 post-apply
  zero-pending 证明不可达。Owner-only container admin 路径存在，但不解决该硬合同。
- 不受影响的 rehearsal 已完成：owner-only dump SHA `3abf0ded…`，restored sibling
  pre-fingerprint=`ee07ff59…`；034 两次 apply 均收敛到 `069c3345…`，catalog digest
  `9da00c4e…` 与 seed `created_at` 不变；真实 `quant_app_runtime` enqueue/replay 成功，
  policy UPDATE 被 `InsufficientPrivilege` 拒绝。其后 dry-plan 仍明确列出
  `would_apply=034_local_research_resource_envelope.sql`，因此不能替代缺失的 pending 证明。
- 当时依约停止 Task2 formal apply 与所有依赖动作：已完成只读 live dump 与 sibling
  restore/rehearsal，但未 apply 正式库；未安装
  HQA wrapper，未 ff/build/restart 部署镜像，未改 LaunchAgents/paper-cycle，也未产生
  research/job/candidate/sleeve/order。详见两仓 `BLOCKED.md`；无自动 NEXT。

### 13.31 034 apply + deployment readiness stop（2026-08-25）

> **MIGRATION/DEPLOYMENT EXECUTED，WEB CHAT 仍 BLOCKED。** 业务数据零写，但
> `chat_write_ready=false`，所以没有达到本 goal 的完成条件。

- 正式 034 只调用一次，exit 0：fingerprint `ee07ff59… → 069c3345…`；live 与
  sibling 的 table/10 columns+FK/5 checks/2 indexes/owner/ACL/fixed seed exact。
  `quant_app_runtime` SELECT=true、UPDATE=false，直接 UPDATE 返回
  `InsufficientPrivilege`。正式 jobs=`8`/active=`0`、orders=`0`、positions=`6` 未变。
- HQA `scripts/install.sh` 成功；Platform deployment mirror ff 到 `b0cca39` 并 build
  `23/23`；HQA deployment mirror ff 到 `c0cecfe`。OAuth/backend/frontend/connector
  已恢复，`/v1/models`、Hermes、backend、frontend endpoint ready。
- 新 `com.aiquant.d34-research-worker` 安装，空队列 `runs=3 / last=0`；旧
  `d34-worker`/`factor-automation` 的 `launchctl print` 均 113、plist absent。
  paper-cycle 未 kickstart/改 plist，仍 `runs=6 / last=0`，SHA `62c7d7d6…`。
- book/account/sleeve tree 与两 CSV SHA 全部与开工前相同；book
  verified/hung/fossil=`1/1/4`、requests=`1`、candidates=`2`，未新增 live
  research/job/candidate/sleeve/order。
- 阻塞因果：connector 在 local_trust 下以 synthetic digest `d92db74b…` acquire
  liveness，直接 probe/连续空 cycle 均 ready；backend `composer_readiness` 却调用
  `runtime_identity_observation()`。部署镜像按任务要求保留两份受保护 CSV dirty，因而
  clean Git boot digest unavailable，backend 投影
  `connector_liveness_unavailable / chat_write_ready=false`。现任务明确禁止修改其他
  source/tests，故未做一行式 source 修复、未改 liveness DB、未伪造 ready；等待另行授权。

### 13.32 Local-trust Web Chat readiness closure（2026-08-25）

> **COMPLETE / LOCAL DEPLOYED / NOT PUSHED。** §13.31 保留发现回归的历史事实；
> 其“等待授权”已经主人新任务明确解除。

- 现有测试先 RED：`test_trust_mode_never_promotes_public_chat_write_ready` 禁止调用
  `runtime_identity_observation()`，旧实现在第 114 行失败。GREEN commit `4e7c2c4`
  仅在 local-trust 分支使用 `trust_runtime_digest(settings)`；release 分支仍断言收到
  Git runtime digest。未新增测试节点，聚焦套件仍 15+15=`30 passed`。
- Ruff check、format-check、`git diff --check` 通过。Platform mirror ff-only 到
  `4e7c2c4`；只 kickstart backend，PID `33504 → 12408`。Hermes/OAuth/frontend/
  connector PID 分别保持 `26928/27142/33539/32616`。
- Live health：`admission_mode=local_trust`、connector `ready/reason=ready`、worker
  `agent-v02-release-local-1`、mode `supervised_dispatch`、session lock held；
  `chat_write_ready=true`、`composer_write_ready=true`。Public chat/public write/
  release/live trading 均 false，kill=true、paper observation=true。
- 零写：book SHA `8e389c56…`、account tree `78324519…`、sleeve tree
  `5e5c3588…`、两 CSV `a7df4edd…/7654ccbb…` 前后相同；jobs=`8`/active=`0`、
  orders=`0`、positions=`6`、book verified/hung/fossil=`1/1/4`、requests=`1`、
  candidates=`2`。未发送聊天或 POST，未运行真实 research/provider/hang/paper-cycle。
- 正式 034、worker/旧 label 退役与 §13.31 业务零写证据保持有效。无 blocker、无 push、
  无自动 NEXT。

### 13.33 Final readiness review closure（2026-08-25）

> **READY_FOR_REVIEW，不是 SEALED/PASS；LOCAL DEPLOYED / NOT PUSHED。** 本节是
> 最终一次定向 review 的现行收据；§13.29–§13.32 保留各自发生时的历史事实。

- 第一轮独立 review 发现 local-trust admission 未读取既有
  `local_mutation.enabled/composer_open`，会在 connector 实际拒绝 dispatch 时仍投影
  `chat_write_ready=true`。沿用现有测试节点先 RED，原文为关闭开关后
  `assert True is False`；Platform `26176f4` 加入
  `local_mutation_disabled/local_composer_closed`，没有新增开关、fallback 或 retry。
- 主人复核又指出原测试没有覆盖 `release.ready=true + local_trust=true` joint state。
  同一现有测试节点把 release mock 改为 ready，RED 原文为
  `assert 'release' == 'local_trust'`。Platform `3d87e9d` 让 local trust 明确优先，
  并在 local trust 开启时令 release/public 投影全部为 false；digest 仍为 trust digest。
- 聚焦门仍为 `tests/test_local_trust_mode.py + tests/test_composer_readiness.py` 共
  `30 passed`；Ruff check、format-check 与 `git diff --check` 通过。Platform 最终
  source/mirror 为 `aef6f21`。
- Platform mirror ff-only 到 `aef6f21`，只手工 kickstart backend，PID
  `38274 → 53223`。Hermes/connector 另因 SIGTERM 由 LaunchAgent 自动恢复，本轮没有
  手工重启。Live health 仍为 `admission_mode=local_trust`、connector
  `ready/supervised_dispatch`、chat/composer=true；public/release/live=false、kill=true。
- 两份受保护 CSV SHA 仍为 `a7df4edd…/7654ccbb…`。§13.32 的 account/sleeve hashes
  只证明当时 deployment window 零写；其后 06:15 paper-cycle 按既有日历自然运行，
  因而当前树哈希变化，不是本收口手工触发。本轮未 POST、聊天、research、provider、
  hang、手工 paper-cycle、migration 或 push。
- joint state 已闭合；当前无 blocker、无自动 NEXT。

### 13.34 Local usability repair + browser audit（2026-08-25）

> **本片已修复并本地部署；全项目仍是 READY_FOR_REVIEW，不是 SEALED/PASS。**
> 本节替代 §13.33 作为当前接班收据；没有自动 NEXT，也没有 push。

**源码与根因：**

- HQA `4329038`：退役旧研究入口时误把“新写入白名单”和“历史 journal 重放白名单”
  合并，运行库 8 条合法、已过期 `paper_intake` 令每次新聊天在写入前报
  `stored payload intent kind is invalid`。新写入仍只准 `conversation_turn`；
  `paper_intake/research_start/research_continue` 仅可作为历史事件重放，旧产品没有恢复。
- Platform `1232498`：真实 SPY 期权链 1964 行中，30 条长期无成交合约误杀整条
  ATM30；纽约 09:30 前又被当成新 options session。现在全链仍做身份/数值校验，
  只对最终 ATM30 同 strike CALL/PUT 两腿做严格时效校验；盘前 `last` 仅在相邻
  session、时间不未来、有限正成交量等条件全满足时绑定上一 session，否则 fail-closed。
- 同一提交把模拟仓分成正式 / 待完成挂仓 / 手动实验 / 历史测试四类；正式投入
  `[私有金额省略]`、正式可用现金约 `[私有金额省略]` 与未知策略净值分开，不再把 4 个 fossil cash
  合成“已划拨”。策略仓、运行状态与每仓操作默认收起。
- 中文呈现沿 digest-bound candidate 写入未来生成因子、聊天结果和新挂仓；现有两条
  candidate、当前正式仓和历史结果使用精确只读映射。ID/digest 只在折叠技术信息；
  `Automation · fresh` 等旧条目明确标为“历史快照 · 已过期”。Platform `7de1d49`
  又补齐运行中组合风险限制的中文说明。

**机器门：**

- HQA 全套：`1876 passed, 4 skipped in 279.57s`；intent 聚焦 `60 passed`；
  Ruff check/format 与 diff-check 通过。
- Platform 受影响 Python：options `218 passed`；assistant/D34 `128 passed, 9 skipped`；
  Hermes results `57 passed`；前端静态契约 `15 passed`。Ruff 与 diff-check 通过。
- Frontend full Vitest（`1232498`）：`100 files / 570 tests passed`；`7de1d49` 映射
  聚焦为 `17 passed`。TypeScript、full ESLint、OpenAPI generation/check 通过；
  source 与 deployment build 均生成 `23/23` 页面。
- 独立只读 diff review 最终结论：无 P0/P1/P2 blocker。

**部署与真实浏览器收据：**

- HQA mirror ff-only 到 `4329038`；Platform mirror ff-only 到 `1232498`，随后到
  `7de1d49`。第一次 stack restart 在 launchctl bootstrap 返回 EIO；原命令只重试一次，
  第二次 build 成功后 backend/frontend 安装收敛；connector 再用既有安装器恢复。
  最终 Hermes/OAuth/backend/frontend/connector 全 ready，chat/composer=true；
  release/live=false、kill=true、paper observation=true。
- 浏览器用最小问候“你好”真实发送，状态从排队到成功，Hermes 原文回复
  `你好。今天想做点什么？`。该动作创建一条普通聊天 turn；未派研究、未挂仓、未交易。
- SPY 卖方筛选真实 Futu 路径返回：正股 `763.47`、9 个到期日、100 条筛选行，
  不再出现 `atm30_iv_quote_stale`；宽表为单行紧凑行。
- 模拟页折叠摘要为 official/pending/manual/fossil=`1/0/0/4`；展开后显示正式初始投入
  `[私有金额省略]`、正式可用现金 `[私有金额省略]`、策略净值未计算，历史测试仓另折叠。
- 推荐页确认调度与 Futu 数据源正常，但 2026-08-24 是旧 v1 快照；页面明确显示
  “等待新版扫描”。现有 Hermes cron `hqa-options-collect` 下一次为 23:00；没有手工扫描、
  没有 v1 fallback、没有伪迁移 legacy IV history。买方页仍因正式 v3 IVR 样本不足而
  诚实 unavailable，不将 legacy 单合约量表充当真值。

**未做：** 没有 migration、research job、hang、paper-cycle、live/public/release 开门、
数据库修账或 push。正式 `[私有金额省略]` 历史账裂口仍只读，边界不变。

### 13.35 OP1r 期权推荐可用性修复（2026-08-26）

> **本片已实现、本地部署并完成真实按钮扫描；整体仍是 READY_FOR_REVIEW，
> 不是 SEALED/PASS。** 本节替代 §13.34 作为当前接班收据；没有自动 NEXT、没有 push。

**主人裁决与根因：**

- 自动流程从 23:00 改为周一至周六 **22:00**；页面恢复“立即更新今日推荐”。旧 POST
  被固定成 `409 scheduled_only`，而“刷新列表”只重读旧快照，用户无法补充当前数据。
- `min_samples=30` 只用于 IV Rank 稳定性，却被误接成推荐硬门；主排序本来就是
  `正超额年化 EV × 流动性`，现改为 IVR 未成熟显示“积累中 n/30”，不再阻断首日推荐。
  非法 IVR、陈旧报价、事件/除息真值与既有 OI/价差/Delta/DTE/正 EV 硬门均未放宽。
- 旧逻辑任一 ticker 失败会清空全页；现保留成功标的结果并显示覆盖率。真实 0 条仍显示
  “没有合规推荐”及具体中文原因，不强行凑数。

**实现与代码收据：**

- Platform `a4728d8` 交付共享 `daily_task` 深模块、`POST /api/options/daily-scan/run`
  的 202 后台执行/409 去重、逐 ticker 状态、IVR warming、部分快照、11 列紧凑中文表和
  六态页面；`e576dd0` 补精确前端响应类型；`e3ae806` 把真实 Playwright fixture 迁到
  generation 指针；`b016663` 同步长期合同；`ea07a35` / `43321bb` 补全排除原因中文。
- HQA `15e9c4c` 把 dormant LaunchAgent 合同改为 22:00，并让机会消费者严格跟随 v3
  `data_file + sha256 + line_count` 原子绑定；旧 v1 仍只按其历史路径读取，不冒充 v3。
- 同日快照使用 generation data file + 单一 meta 指针提交；meta 提交失败仍保留上一份
  有效结果。较旧同日行情不能覆盖较新快照；同日 IV observation 单调 upsert 后再算 IVR。
  partial meta 强制成功数 + 唯一失败 ticker = universe，候选与失败集合不得相交。
- 后端重启遗留的 queued/running 状态会用同一 flock 只读探测并投影为 interrupted；
  GET 在“读取 running 后任务恰好完成”的竞态中会重新读取状态，避免假失败。

**机器门与独立复核：**

- 后端最终聚焦：`449` tests collected，执行到 `[100%]`、exit 0；changed-file Ruff 与
  diff-check 通过。独立 code review 首轮发现 2 个 P0 / 5 个 P1，复核又发现 2 个 P1；
  generation 原子性、empty watermark、同日 IVR、覆盖率、锁根、orphan 竞态和状态兼容
  均以新 RED→GREEN 测试闭合。
- 干净具名 worktree 的 Platform Python 全套执行到 `[100%]`、exit 0。首次隔离运行因
  worktree 缺 `src/frontend/node_modules` 产生精确环境失败；绑定主仓依赖目录后原样重跑全绿，
  并另发现/修复缺少 `OptionsDailyScanTaskStateResponse` 精确导出。
- Frontend full Vitest：`100 files / 589 tests passed`；TypeScript 与 full ESLint 通过；
  source/deployment production build 均为 `23/23` 页面。真正设置 `PW_E2E=1` 的隔离
  Playwright 首跑发现旧 fixture 未带 `data_file`，修复后 `8 passed (17.3s)`。
- HQA 干净具名 worktree全套执行到 `[100%]`、exit 0；signals 聚焦 `21 passed`；
  options-collect/install 聚焦通过；跨仓 consumer 的 generation/空快照测试先红后绿。

**部署与真实收据：**

- OP1r Platform 代码锚点为 `43321bb`；当前 Platform source/mirror 检查点为
  `5d5dac9`，其中另一个会话的独立前端提交为 `8c229e0`。HQA 产品代码锚点为
  `15e9c4c`；其后的 current-plan/README 提交只同步收据与指针。
  两份受保护 CSV SHA 仍为 `a7df4edd…/7654ccbb…`。Hermes cron job
  `98f13cc7fa7b` 已原位改为 `0 22 * * 1-6`，下一次为 2026-08-26 22:00；未创建第二调度器。
- 首次 `local_mac_stack.sh start` 在成功 build 23/23 后遇到 launchctl EIO。未盲目整栈重跑：
  只恢复 OAuth proxy，再因旧 8642 进程退出竞态定向 kickstart Hermes，最后定向重启
  backend/frontend。终态 Hermes/OAuth/backend/frontend/connector 全 ready；
  `chat_write_ready/composer_write_ready=true`，public/release/live=false，kill=true。
  并发前端会话随后又执行共享栈重启并 bootout OAuth proxy；本片最后只重装该既有
  LaunchAgent，Hermes 与 connector 即恢复 ready，没有再次整栈重启。
- 浏览器真实点击一次“立即更新今日推荐”：立即进入后台，状态从 earnings/VIX 到
  `0/34 → 34/34`，页面可离开；扫描期间高级财报/VIX按钮禁用。第二次 POST 真实返回
  `409 options_scan_already_running`，没有双扫。
- 真实扫描耗时 22 分 18 秒，终态 `completed_with_warnings`：目标交易日 2026-08-25，
  Futu `33/34` 成功，BRK.B 为 `ValueError`，快照 `status=empty`、`as_of=2026-08-25T13:30:00Z`、
  candidate=`0`。排除原因已无 `iv_rank_missing`；当前主要是 Delta/OI/价差/事件证据和
  `non_positive_excess_ev=584`。页面自动切到有效空结果，展开详情没有内部 reason code，
  显示具体中文原因；没有把真实 0 条伪造成系统不可用或强行推荐。

**未做：** 没有 migration、research、hang、paper-cycle、模拟成交、live/public/release
开门、正式账修复或 push。另一个并发会话的 collection/nav/paper 前端 WIP 未被本片暂存、
  删除或认领；它由该会话独立提交并部署为 `8c229e0`。本片全量结论只绑定干净验证
  worktree 和 OP1r 精确 commits，不把该 75 文件提交计入本片成果。兼容性另在当前
  `5d5dac9` 重跑：Frontend `115 files / 673 tests passed`、TypeScript/full ESLint 通过，
  deployment production build 为 `25/25` 页面。

### 13.36 期权推荐现役合同与证据勘误（2026-08-26）

> **当前接班点；整体仍是 READY_FOR_REVIEW，不是 SEALED/PASS。** 稳定代码锚点为
> HQA 调度/消费 `15e9c4c`、Platform OP1r `43321bb`、物理 EV/除息修复
> `a307b77`；current source/mirror HEAD 必须现场重查。没有自动 NEXT、没有 push。

§13.35 的 22:00/页面后台/IVR warming/partial-scan 实现收据继续有效；其后
`a307b77` 修正了旧期望移动亏损近似、接入除息证据并修复 BRK.B provider symbol。
完整公式、代码锚点、`/private/tmp/options-verify` 的 34/34 Top20 hashes、同 session
复扫后 canonical 1/34 降级快照以及“22:00 尚未自然触发”的明确边界，统一见
[`../receipts/2026-08-26-options-recommendations.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-08-26-options-recommendations.md)。
日常操作与只读排障只按
[`../runbooks/options-recommendations.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/runbooks/options-recommendations.md)；
隔离验证产物不等于正式页面快照，不改写 snapshot 或 Hermes cron registry。

### 13.37 Hermes 对话活动可视化与 connector 非阻塞修复（2026-08-27）

> **本片已实现、本地部署并完成只读浏览器验收；整体仍是 READY_FOR_REVIEW，
> 不是 SEALED/PASS。** 本节替代 §13.36 作为当前接班点；没有自动 NEXT、没有 push。

**根因与实现：**

- Platform connector 在 Run 仍为 accepted/running 时也调用 HQA `events`；该操作读取
  live SSE 直到 stream close，因而一个长 Run 会挡住同一 worker 后续 cycle。Platform
  `4d3046d` 改为非终态只读 status 后立即返回；终态仍必须读取 gap-free replay、匹配
  terminal event 并生成 evidence digest，未削弱终态证据合同。
- 同一提交新增 owner/workspace/command 绑定的
  `GET /api/workspace/{workspace_id}/commands/{command_id}/activity`。浏览器不提交或接收
  Run/Session ID；接口只返回通用阶段、终态、最后活动时间、工具成败与耗时，不返回
  工具名、参数、输出、错误正文、message delta 或 reasoning 文本。
- `/hermes` 侧栏复用既有 workspace follow 与样式，显示排队、交给 Hermes、分析、
  使用工具、生成回复、完成/失败，以及正在连接、实时连接或定时获取进度。SSE 只有收到
  `ready` 才标记实时；重连期间明确显示中断。活动查询只在命令运行且侧栏可见时启用，
  终态/历史命令不轮询，请求切换时传递 AbortSignal。动态时间移出 live region，active
  tool 不重复播报；没有引入 Pi runtime、依赖、原始思维链或 provider token stream。
- Platform `679afcf` 同步了两份 README、AGENTS、文档索引、总览、系统地图、Hermes
  用户指南和 connector runbook；文档只记录上述已落地事实。

**验证与部署：**

- Python 受影响集合 103 collected，执行到 `[100%]`、5 skipped、exit 0；Ruff check、
  format-check、OpenAPI response/type generation 与 `git diff --check` 通过。
- Frontend 聚焦为 `4 files / 43 tests passed`；TypeScript、目标 ESLint 通过；source 与
  deployment production build 均显示 `Generating static pages (25/25)`。
- 两轮独立只读复核先发现历史/隐藏侧栏永久轮询、SSE 假实时、live-region 重复播报和
  长周期发送 spinner；最小修复后 code review 为 APPROVED，UI/a11y source review 为
  PASS_FOR_SOURCE_REVIEW，无 P0/P1/P2 blocker。未做 VoiceOver 实机认证。
- Platform deployment mirror 从 `072795a` ff-only 到 `4d3046d`，再到文档提交
  `679afcf`；两份既有 options universe CSV dirty 原样保留。标准 stack start exit 0，
  Hermes/backend/frontend/connector ready。8645 曾由 2026-08-26 遗留的同命令孤儿代理
  占用，精确终止该 PID 后现有 `com.aiquant.hermes-oauth-proxy` 接管；最终 LaunchAgent
  running 且 5 秒直接 probe 为 HTTP 200 / 1.68 秒，但 stack `status` 的更短探针会间歇
  报 `ready=false`，不得把任一瞬时值写成永久健康。
- 浏览器只读打开既有 managed Session；真实状态卡原文为 `回复已完成`、
  `最后活动 14:38:46`，卡内一个 polite status、无 tool 卡、无连接矛盾。页面应用来源
  无 console error/warn；只见浏览器扩展自身 warning。没有发送新消息，因此运行中的
  分析/工具状态只有聚焦测试与源码复核证据，不冒充真实 provider 观察。

**边界：** 未运行 research、hang、paper-cycle、模拟成交、期权扫描或 migration；未改
live/public/release、kill switch、paper 权威或正式账，也未 push。Pi 示例只作为交互
参考；现役 Hermes Run 事件与 Platform BFF 已足够，不新增第二套 agent runtime。

### 13.38 模拟运行、资金所有权与 Hermes 侧栏收口（2026-08-27）

> **本片已实现、本地提交/部署并完成受影响路径验收；整体仍是
> READY_FOR_REVIEW，不是 SEALED/PASS。** 本节替代 §13.37 作为当前接班点；
> 没有自动 NEXT，没有 push。

- `/library` 用户动作改名为“启用模拟运行”。候选必须在研究 verified 之外通过
  DSR、与已启用策略的相关性和两倍成本门，才能从未预留手工现金分配
  10,000 美元策略仓。启用动作本身不立即买入；精确孤儿恢复不重复分配。当前
  a604 因成本门未通过仍只供研究复核，本片未创建新候选或启用新策略仓。
- 手工买入/新策略仓使用 `manual_available_cash()`；手工 SELL 只能消耗手工 lot，
  策略 SELL 只能消耗目标 sleeve lot，且使用计划的精确卖出数量。
- d489 报错的根因是 canonical allocation ledger 缺一条 2026-08-18 的历史分配事件。
  已先生成 0600 SQL 备份，再只追加 correction `ledger-beecf6d1e87b`；ledger 21→22，
  经济状态 SHA、现金、手工现金和 d489 sleeve 现金均未变，integrity/reconciliation
  恢复 `in_sync`。
- Hermes 进度改为对话内 Hermes 头像后的通用 lifecycle 状态和不确定进度条；
  桌面侧栏可拖拽/键盘调整 320–720px，移动端仍为抽屉。会话列表清理空会话、
  `web_` 与 Discord 传输前缀。
- Platform `default` 模拟账户现场基准币种为 USD；截图的 [私有金额省略] HKD 来自另一个
  Longbridge 账户。HQA `hqa-quant` v1.20.0 使未指明数据源的我的持仓/资金/模拟仓
  问题先读 Platform `default`；Longbridge 只在用户明确指定时使用。
- 代码锚点：Platform `277e91a` 与 `0f57223`，HQA `8ca8ab1`；Platform 文档
  `6ac9ab6` 与事实校正 `6349778`。Python 受影响路径 259 passed / 9 skipped，Frontend 54 tests，gateway 27 tests，
  HQA skill 3 tests，Playwright 1 + 5 tests，production build 25/25。两位独立复核分别为
  APPROVED 与 PASS_FOR_SOURCE_REVIEW。

完整的数据 hashes、备份路径、测试摘要、界面参考和未覆盖边界只看
[`../receipts/2026-08-27-paper-activation-hermes-ux.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-08-27-paper-activation-hermes-ux.md)。
本片未运行 research、paper-cycle、模拟成交、期权扫描或实盘；静态检查只另记录了
composer receipt 前网络调用缺显式 deadline 的可暂缓风险，本次未复现卡死，也未扩大实施。

### 13.39 真实浏览器工作流与 canonical 账户闭环（2026-08-28）

> **已实现、部署并以真实 Chrome/provider 验收；整体仍是 READY_FOR_REVIEW，
> 不是 SEALED/PASS。** 本节替代 §13.38 作为当前接班点；没有自动 NEXT、没有 push。

- Platform `9d0efee`/`b0615fd` 修复 composer 30 秒 deadline、模拟账户即时冻结状态、
  pending 人话提示、模拟运行术语、当日 blocked 口径、期权逐秒耗时、财报合并与
  yfinance 六并发；Platform 文档锚点 `4b7e4e3`。
- HQA `d51e376` 使 installed `paper account-show default` 只读 canonical loopback
  snapshot，不再读取 source file account。首次真实 provider 回答暴露 `999691.37` 错账；
  修复后同一问题的币种、余额与 API 一致；私人回答正文及金额未公开。
- 浏览器创建并取消 AAPL 1 股 @ 0.01 美元 pending 模拟单，0 fill，终态账户冻结、
  reserved cash 0、pending 0、持仓 7、reconciliation `in_sync`。未创建 research、
  candidate 或 sleeve；未手搓 paper-cycle、未触发 live。
- 部署后浏览器扫描 2026-08-27 快照为 30/34 成功、4 Futu 失败、候选 20；终态明确
  partial，不把成功行或 health 冒充 34/34。
- Platform 受影响 Python `118 passed`，Frontend `98 passed`，浏览器用例 `2 passed`，
  build 25/25；HQA `tests/test_install.py` `114 passed`；独立复核 APPROVED / PASS。

完整 session、订单、扫描时间、红绿反馈和保留边界只看
[`../receipts/2026-08-28-browser-workflows.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-08-28-browser-workflows.md)。

### 13.40 个人助手实际使用评估与修复（2026-09-05）

主人本次要求按个人自动化目标全面评估并修复，明确代码和实际效果优先于可能过时的文档。此次以当前页面、API、正式历史日志和相关回归验证为依据。

- 数据库停机导致聊天/worker不可用，恢复原 `quantplatform-db` 后本机聊天真实回复成功。
- 推荐每标的最多2条；筛选接入当前财报/除息，历史除息不再冒充未来证据，拒绝原因完整展示。DELL真实链路有数据，但当前仍未通过卖方条件。
- Qlib Rank/EMA语义与生成因子lookback修复；same-chat以结构化公式固定复现一次，Platform独立回放同源目标权重。新完成研究通过既有DSR/相关性/成本/现金检查后自动启用一个$10,000模拟策略仓，覆盖此前“新研究必停候选”的描述；旧候选与持续方向不批量自动启用。
- 无待执行计划的日常runner不再重新估值并写全账户；有成交和journal恢复的原语义保留，未手搓观察日或交易。
- 对话成为Hermes主区，技术产物折叠；盯盘按当前页取数据并显示近期强弱及行情深链；统一页面色彩、排版和导航。

完整发现、测试、部署与未覆盖项见 Platform `docs/audits/2026-09-05-personal-quant-usability.md`。本次未证明任意论文/视频自动复现或连续每日模拟均已成功；复杂组合/盘中/期权策略仍不属于当前日线因子执行器能力。

### 13.41 市场研判、浮窗与日报措辞（2026-09-05）

主人根据实际截图要求修复问号说明遮挡、简化顶栏，恢复市场页的估值与泡沫判断意义，并修改历史日报与后续生成措辞。产品代码为 Platform `6a06e1bd`，未修改 HQA 已有未提交代码或模拟交易执行路径。

- `InfoTip` 使用原生 popover 顶层，顶栏保留搜索、Hermes、模拟状态、语言与设置，减少边框和图标歧义。
- “市场研判”默认美股风险，另设亚洲泡沫与辅助个股行情。美股接入估值历史和FRED利差，亚洲接入11只ETF发行人估值；各指标展示来源、日期和含义。风险分、依据、后续观察条件及Grok解读在页面前部，旧行情明细折叠。
- Grok复用现有周月报客户端和Hermes本地xAI代理；GET读缓存，显式更新抓数据并生成解读。下行压力与上涨过热分开，覆盖不足不显示0分；当前分数不声称是崩盘概率。
- 定向修订27条日报和9条周月报，共96个文字字段。备份与逐字段验证留在本地，数字、账户数据和引用保留。真实生成路径为每日代码模板、周月报Grok，两处均改为普通中文。

详细验证、部署与真实模型结果以 Platform `docs/receipts/2026-09-05-market-outlook-and-brief-copy.md` 为准；本片未创建研究作业、手工模拟周期或交易，不包含全系统重新认证。

### 13.42 Grok 4.6、自动市场检查与真实证券目录（2026-09-05）

按主人后续要求，市场研判、周月报使用Grok 4.6/xhigh；Hermes主配置保持已正确的4.6/xhigh，X Search/MoA Grok选项同步。19个旧4.5网页会话通过正式模型选择API更新后续请求设置，没有生成新消息。RD-Agent固定依赖补丁使xhigh可经LiteLLM实际透传，未触发研究作业。

市场页删除固定三列，把已计算的均线位置、回撤、VIX和期限检查直接写成结果；宏观分组增加巴菲特指标并明确CAPE就是席勒市盈率。美股数据可取得9/9，亚洲ASHR发行人P/E、P/B经核查仍缺失，保持空值。每日17:05既有日程增加同一API的美股/亚洲研判更新。

FinanceDatabase固定CSV快照导入11,629条美股股票/ETF元数据，接顶栏、行情输入、API与CLI搜索，不用于填价格、财报或自动扩大策略/期权范围。真实行情失败的隐式sample回退与无来源local缓存快路已移除。未建立崩盘概率模型、没有制造收益回测或模拟成交。

完整测试、模型延迟/错误、镜像和正式页面结果见 Platform `docs/receipts/2026-09-05-grok46-market-assistant.md`；两仓现有用户AGENTS与HQA代码WIP未纳入本片。

### 13.43 策略与因子、历史对照及 Grok 连接修复（2026-09-06）

按主人最新截图，Platform `51f2f39b` 实现只读研究目录、源码介绍与流式 Grok，`cf5fa8d8` 将结果置于实现细节之前，`dab8f2f7` 修正无有效样本的因子显示。现有 HQA 产品代码和两仓 AGENTS/其他 WIP 未纳入。

- `/collection` 分开呈现 2 份研究、4 个策略模板、7 个因子组件。旧页面将样例组合 Sharpe 复制给每个因子的逻辑已删除；真实 Qlib/Platform 指标分别来自对应原始收据，因子展示自己的 Rank IC。
- 13 项介绍均由真实 Grok 4.6/xhigh 生成并绑定源码和输入。曾被旧多空假说误导的介绍已加入实际执行函数和原始目标权重核验后纠正。生产 worker 只为刚完成的研究生成介绍，失败不改变研究/启用结果，空队列无调用。
- 宏观表显示同评分基线的历史最低、中位数、最高、频率及区间，辅助行情入口可明显展开和收起。
- 完全相同亚洲事实包对照：非流式约 110 秒后 502；流式完整返回。正式共享客户端改为接收流式最终正文并校验结束标志。正常刷新后美股 9/9、亚洲 58/60 的 Grok 解读都成功，缺 ASHR P/E/P/B 不补假数。
- 两研究历史 DSR 更正、未启用/已启用状态保留。双引擎通过表示同一输入的执行一致性，不证明样本外盈利。RD-Agent/Qlib 进一步用于滚动验证、因子增量对照和持续解释的建议单独记录，未自动执行。

完整验证、真实模型请求、页面和部署证据见 Platform `docs/receipts/2026-09-06-collection-and-market-history.md`；采用报告见 `docs/audits/2026-09-06-rdagent-qlib-opportunities.md`。本轮没有发明新研究/回测、改变资金或手工启动模拟观察周期。

### 13.44 参考业绩、滚动模型评价与模拟复盘（2026-09-07）

本轮用户明确授权实施此前三项建议及模板/因子参考业绩。Platform source 已完成：真实 Futu 10 ETF 参考回测及同期 QQQ、Qlib RollingGen/DatasetH/Ridge/calc_ic 的滚动训练测试与成对因子增量、已提交模拟事实的 Grok 4.6/xhigh 解释和17:20日报接线；新研究完成后按 exact candidate 追加独立评价，不改原准入或交易路径。

实际29,359行行情、11个登记项参考结果（草稿仍不可运行）、全因子模型评价及2个已有研究评价已保存。模型基线19折，MACD18折、长窗口代理17折；历史/前向分区与不可计算项分开。模拟只有3个成交观察点，在线预测衰减和日频Sharpe未知，真实Grok解释成功。

相关后端77 tests、评价容器11 tests、前端15 tests及Next生产构建通过。浏览器插件版本失配，未完成真实浏览器交互验收。全局Ponytail提出的四项简化均已处理并验证实际计算不变，第五次检查通过，代码提交为Platform b7d54777。镜像已ff、正常构建启动，`:3001`新页面与同源评价接口通过；本HQA只有当前文档改动。

不重算已完成的参考/模型/Grok；完整路径、真实数值、部署与未验证边界见Platform `docs/receipts/2026-09-07-qlib-research-evaluation.md`。没有其他自动NEXT。

### 13.45 按用途研究与回测方法修复（2026-09-07）

用户明确提出原10 ETF每日Top3不适合概括个股因子，授权审计、构建多因子与公开方法研究、使用RD-Agent探索，并只读检查其GitHub旧项目。本轮新增9项用途分离的固定研究（个股月动量、价格三因子、跨资产轮动、指数趋势与RSI2回归），直接展示真实标的名单、公开来源/改编、主基准和同池对照、费用/风险、逐年及分期结果。默认页为“按用途研究”，原ETF配置保留为诊断。

修复MACD跨标的价格尺度、缺bar形成/执行日历、Qlib标签退出开盘与组合终点不一致、底层首日收益/本金峰值四组问题。独立Model QA的反例复核以及新9方案未来行情扰动/训练隔离检查通过。因实际数学变化，上一节3份旧评价已真正重新计算为新run，未重绑旧结果digest；原运行保留。

Futu31标的91,016行真实行情齐全，无mock；9方案全部完成。实际RD-Agent APIBackend经已有Grok4.6/xhigh链路一次冻结3条公式，仅输入截至2021训练统计，再将3条全部评价。三条2025起均未胜同股票池等权，保留不佳结果，未追改公式或新开一批。固定24股月动量累计800.10%，但静态现存名单有幸存者偏差、不是找回旧项目800%也不是前瞻收益证明；同池风险调整表现仍需比较。

Platform代码`20e0ebae`经Ponytail第三次检查通过提交，17:32+08镜像ff并正常生产构建启动；`:3001`新默认页面、用途研究和原重算API均200/ready。当前研究`study-10b60ea40d94441abadb5ccf2b668fb5`。HQA只同步本节与当前指针，保留其他已有WIP，未改运行产品代码、发canonical研究、启用策略、写账户或手工跑模拟周期。

完整方案、全部真实结果、旧仓库发现、验证与部署边界见Platform `docs/receipts/2026-09-07-purpose-specific-research.md`；独立审计见`docs/audits/2026-09-07-core-backtest-methodology-audit.md`。浏览器工具版本失配仍在，未声称截图/完整浏览器交互验收。没有自动NEXT；不重复已完成的数值或模型调用。

### 13.46 研究可追溯、多因子定义与执行一致性（2026-09-09）

用户明确要求修复研究报错与Top5展示、独立核查800%收益、更新因子探索时间范围并连接多因子研究到模拟。主体Platform `78b7f0df`、HQA `989cbd3`本地提交并fetch/ff到部署镜像，正常生产构建启动；新Hermes策略库Skill/wrapper通过单独安装器安装，不包含HQA已有WIP。

- FileNotFoundError定位为LaunchAgent PATH缺Docker，稳定路径解析与分阶段恢复使原9项研究保留并补完诊断。新页面直接显示方案、排名日期、TopN、目标、成交、现金和全期利润贡献。
- 独立复算105个月、641笔成交确认800.104976%/806.378839%，不是按目标收益调参；科技股与静态幸存者选池偏差明确保留。
- 实际Grok4.6/xhigh使用2022-09-01至2026-09-08研发信息冻结3条公式，全部结果保留。历史分区只称A/B/C，不冒充未见样本外。
- StrategyDefinition保留不同策略的公式、初始化历史、因子窗口/方向/权重、股票池、日周月频率、资金比例和现金规则。历史与paper共享决策，真实开盘重算预算；Qlib原生执行独立核对，新增组件IC/冗余/删一因子与真实7折Ridge对照，不自动替换策略。
- 从研究、公式或带真实快照的普通回测保存到“我的策略”，组合与验证有精确版本、来源与准入收据；Hermes新CLI复用领域服务，不是完整FactorRDLoop。独立审计四项反例修复后通过。
- 浏览器插件恢复并完成正式页面保存与启动验证；真实API/CLI交叉运行又发现Python3.11/3.12统计尾数导致重复trial冲突，窄修与最终重试以Platform本轮收据为准，不隐去失败记录。

最终新定义日程仍受`paper_cycle.py`禁止修改约束：无预计订单时需要创建真实开盘检查，尚待主人针对这一处明确允许。`execution_ready=false`阻止新策略启用；本轮没有手工周期、补成交、修改旧策略资金或打开实盘。仅研究/验证成功不等于已模拟运行。完整事实见Platform `docs/receipts/2026-09-09-strategy-research-workflow.md`与`docs/guides/strategy-library.md`；不自动开展别的计划。

### 13.47 Grok Bot 团队、持续授权与真实外部研究闭环（2026-09-09）

主人随后明确要求正式接入已登录的 Grok Bot、配置七角色、取消重复人工研究确认，并自动完成发现、回传、本地回测和多因子验证。本次授权覆盖新定义日程所需的窄修，上一节记录的执行阻塞已解决；历史正文保留。

- Grok Bot 0.44.0 已保存七角色和“六成员主群＋独立质检私聊”的分工；工作群名“Hermes 日线投研”。唯一总监 routine“每日因子发现与本地验证”已开启，每天18:15 Asia/Shanghai。X 插件账号连接成功，24个读取工具启用、8个写工具关闭。未运行原 HyperGrok 交易安装流程。
- HQA 产品锚点`5791540`、Platform `219b8f81`已本地提交并对镜像fetch/ff，正常构建启动；专用wrapper、Skill、持续授权policy与五分钟worker已安装。新日线提案无需逐项人工批准或手点digest，机器质检保留DSR 0.95、相关0.7与1bp+5bp。只自动启用本 intake 新建且符合条件的增强版本，不批量接管旧候选。
- 新路径固定24股、月Top5、rank等权、最多3成分，每份有基线时仅做基线和增强两组。队列每日最多3份，Bot例行流程最多1份。固定公式校验失败、同提案去重、原子定义归属、暂停恢复和不确定副作用不盲重试均有实现与测试。
- 真实首批`HQA-20260909-01`由Grok发现 near_high_252 并查阅原文、独立质检。首次日期格式错误零入队；Grok根据字段错误修正同一包。17:29:44成功接收，定时worker17:29:50启动、17:30:14完成任务`intake-d39bb34ddb719b7913834176`；17:33由Grok查询实际结果后发回群。修正后submit/show无人工批准卡或自动审核阻断。
- 基线只验证，新增强定义`strategy-a75edc7e728285bd32b8b299`通过自动质检，实际启用[私有金额省略]模拟仓`private-identifier-017`。增强版历史年化20.91%/Sharpe0.913低于基线23.16%/0.936，仅回撤31.93%略优于33.01%；通过质检不等于增加alpha。窗口2018-01-02至2026-09-08、静态选池，明确回顾研究。
- Platform受影响组合116 passed；后续intake49 passed与ruff通过，模拟调度聚焦68 passed属于前述重叠集合。HQA安装器6 passed；独立审查提出的归属/恢复/安装器问题已修复。未声称全仓测试。

首个routine定时触发与新仓自然观察尚未发生于本次收尾；没有手工paper-cycle、补成交、实盘或GitHub push。七Bot及源码存在、首批真实完成、自然定时和未来收益分别判断。本次收据与配置已归档，无自动NEXT；准确ID、安装路径、截图和全部边界见[`../receipts/2026-09-09-grok-bot-integration.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-09-09-grok-bot-integration.md)。

### 13.48 Grok夜间真实研究与诊断说明（2026-09-10）

主人授权Grok Bot为主体从约01:45研究到06:00，Codex经Computer Use调度与修复实际接入问题。
Grok完成Amihud126、Bali MAX21与趋势质量60三份提案，3/3当日名额用尽；两份基线与三份
增强合计5个唯一validation，02/03基线复用。三份增强均未过DSR，趋势质量另相关重复，新增
模拟仓0。原回测和失败保留，不追改参数；第二阶段完成原文/代码/公式审计、候选整理和质检。

02:31–05:16界面因Mac锁屏不可用；05:32恢复后收齐材料、修正报告，不能把锁屏期间称为
持续研究。原每日18:15任务在09-09已真实触发并复用昨日结果；本夜只有一个到06:00的
Codex巡查heartbeat，不重建Grok团队或日程。

使用中确认并修复结果解释问题：Platform `d0b66ef0` 保留status/CLI退出码兼容性，新增
quality_rejected/errored说明；show绑定原归档SHA/run/definition提供DSR/试验数/成本标量；
capabilities结构化窗口和缺失处理，纠正把legacy profile max252套给factor_blend的报告。
52项聚焦测试和ruff通过，本地pre-commit通过、镜像fetch/ff，三份实际show前后统计结果、
events和updated_at不变。Ridge系数、IC时序、相关对手与删一因子明细仍未扩充，不伪称完成。

05:41 Grok已亲自读取新capabilities/show并更新v2包；05:49又修正CSV抽取遗漏，最终49张
资料卡、36个非gap非空公式指纹。它们不是36个有效alpha，也未全部实际编译/回测。社媒检索有403/429限制，
无可升格证据不填假来源。最终截止和原始附件以[本轮收据](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-09-10-grok-overnight-research.md)为准。

### 13.49 Grok开放研究、原生续接与次数限制修复（2026-09-10）

主人不满意产出、早间任务中断和过程不可见，要求检查、X调研并实际调校Grok。界面确认
08:09持续研究请求、08:13解除次数限制意图，以及08:18 intake_daily_budget_exhausted拒绝。
前版配置过早把24股日线适配约束、七角色串行和一次交付即停用于长期探索，已作针对性修正。

- Platform `73da71fa` / `83dc5d31`允许owner将max_proposals_per_day设为null或正整数，正式
  policy已设null，旧作业/试验保留。54项聚焦测试通过，ruff格式问题已修，pre-commit通过后
  镜像fetch/ff；原有质检、身份、并发worker和模拟边界不变。
- 七个Bot持久描述已更新并重开核对。开放研究可按原生问题与公开数据做云端实验，适配版才
  进入Hermes；按需调用专家，不再七人强制串行。云端实验不升级成Platform验证或自动模拟。
- 总监维护active状态、队列、对人STATUS和开放议程。原生“持续研究推进”每15分钟，原
  18:15改“研究日结”只汇总不重启；用户停止时active=false并暂停续研。已见原生手动测试
  成功记录；初始间隔表达式无自然记录后改为日历，明确10:52测试时间点已实际定时成功并
  续接CLOUD-FF研究。同一条已恢复每小时00/15/30/45分，无遗留一次性时间。长期稳定性
  仍需后续观察，不能以一次触发当多日稳定。
- 早间HQA-20260910-01由Grok以原式原ID恢复，job intake-af4dd42ca6d065af3cc18328完成。
  隔夜增强年化18.11%、Sharpe0.931、回撤27.82%，DSR/成本过，但相关0.766未过，无新模拟。
  既有基线14.14%/0.819/26.07%复用。不是靠改提示词获得的独立alpha证明。
- Grok使用原生X工具完成用法调研，Codex核对官方文档并用已登录Chrome复开X原帖；资料、
  policy前后、运行结果、状态/队列/共享配置与截图已留存。实际电脑预览是GUI，不是全部
  后台命令日志；群内改为逐实质阶段的问题/动作/来源/结果/下一步。

完整结论、来源和具体设置入口见[本轮报告](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/audits/2026-09-10-grok-bot-usage-and-recalibration.md)。
没有自动NEXT；用户已开启的Grok持续研究由其原生日程推进，不由Codex重新发明后台研究作业。

### 13.50 并行修复合并、Grok成对评价与模拟观察（2026-09-11）

主人要求同步最新项目和三份agent报告，实施仍必要的修复。Platform主修70d414b5及
独立Futu修复e38c5c4e已提交并fetch/ff部署；HQA d6b4d02/dea3426只包含已核对的
恢复窄修、描述与Skill，未提交其他agent的大批WIP。源代码差异按施工和部署时间解释，
不把mtime当污染证据。OpenD正常且真实读行情成功，7897未监听并不能证明历史断流原因。

新增提案可保留各自股票池/频率/权重/仓位；基线与增强共用冻结evaluation/价格/日期/收益日历，
预声明增量目标后才有新自动启用资格。旧基线评价另存，不改其entry/候选/仓位。
暂停恢复核验完整收据和计算活性，资金动作绑定validation SHA/candidate/evaluation并锁内重验。
三个独立QA反例修复通过。已有Grok组合公式可在capabilities和“我的策略→组合因子”复用并追源。

收益主口径改为累计盈亏/累计投入，新增资金不作利润；真实日终价格、费用、基准使用一致截止日。
模拟成交日与日历触发分开，06:15保留，22:35兼容冬令时开盘；安装后0新运行、日志未变。
真实只读接口9/10总投入[私有金额省略]/资产[私有金额省略]/盈亏[私有金额省略]，并未产生新成交。

Grok总监与原续研描述经Computer Use保存、退出重开匹配；原15分钟及18:15日程保留。
角色按需协作、先查本地结果、明确开放/可落地队列，不再无限审计公开收益序列代替可执行研究。
新协议首个自然投递、自然成交与长期效果尚未实演；残差相关、持续IC、日志轮转与DSR历史重判未实施。
准确验证范围、所有提交/安装/数据不变证明见[本轮收据](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-09-11-intake-paper-repair.md)。
无自动NEXT；既有Grok持续任务和模拟日历继续各自运行。

### 13.51 Longbridge备用与公司研究（2026-09-12）

主人明确要求读取全部Longbridge Skills并实施备用数据源、补充公司基本面能力。
Platform主体`f6f027ea`、HQA工具`21c3827`已本地提交并fetch/ff到部署镜像，
生产构建后仅正常重载backend/frontend，窄安装公司研究wrapper/Skill，不重启OpenD或修改日历。

- Futu继续默认，Longbridge新增严格CLI客户端和完整日线provider；显式备用入口整批换源、
  保留来源/复权/错误，不把最新1000根偷充长历史。缓存和实时读取共用已完成交易日完整性检查。
- 侧栏“公司研究”包含概览、五季三表、8项公式指标/报表检查、事件与第三方观点、实际数据权限，
  支持最多4家已有快照并列。原始资料独立快照保存；全源失败保留旧可用内容，不伪造0值或成功。
- Hermes用同一份平台资料，默认紧凑摘要，按需section读原文。当前基本面是观察线索，
  不自动增加intake财务字段，不冒充PIT因子或自动启用模拟。
- 15:08正式页面唯一一次NVDA刷新获得14/14章节、16项财务一致性检查通过；
  15:12唯一一次权限检查6/8可用，指定日期历史quota_exceeded，期权报价permission_denied。
  公司业务构成的来源日期异常仍保留警告。真实接口数据和已安装Hermes工具快照ID相同。
- 181项后端聚焦集成、38项前端、28项CLI摘要、3项HQA安装测试及独立反例验证通过；
  CLI摘要的新增测试及最终页面复验另见收据。Browser/CU原生服务故障后，使用隔离无登录
  Chrome浏览器上下文进行实际产品点击和390px截图验收，不虚报原生浏览器工具正常。

本次没有运行新回测/Grok研判、手工观察周期、改旧资金或实盘；DSR口径与历史重判、
残差相关、持续IC、绩效退出、心跳及日志轮转仍须单独实现或核对其他并行工作，不记作本片完成。
准确代码/测试/权限/截图见Platform[本轮收据](https://github.com/YIBOWAY/ai-quant-platform/blob/main/docs/receipts/2026-09-12-longbridge-company-research.md)。
无自动NEXT；继续工作应从用户的新指令和当时运行记录确定，不重复本轮采集。

### 13.52 全站功能与E2E验收（2026-09-13）

主人在Longbridge完成后追加全量浏览器及所有功能测试。原生Chrome检查正式站各主功能、
既有详情/筛选/局部操作/17手机根页；业务写路径放在禁止正式端口与外网的隔离Playwright环境。
产品代码锚点Platform6a956e2b/HQAc7e98f7；主体产品未因测试红灯而改动。

既有214项矩阵首跑85通过/114失败/15跳过；781项前端Vitest全通过。
旧布局方向/宽度前提修正后补生命周期与独立案例，精确多轮会话重连通过；
stop/approval/fork/typed-result仍受旧fixture/dock路径阻断，不能称完整实际Grok链验证。
大量失败是旧测试契约，另有真实产品缺陷：研究成果422/同名不可辨、默认sample与未醒目标记，
期权IV×100及到期日不一致、对冲schema500、模板健康100、日报成本价回退与账户数值差异、
盈亏图零高度、手机期权工具正文挤压等。所有结果保留，不修改golden或降低业务断言。

仅窄修七个测试harness/spec，隔离默认数据/模型/目录和源码.env，修正写死正式端口与错误种子路径。
全部测试服务关闭，18个本次编译副本清理，报告/trace/截图保留；未改正式资金、创建研究/模型调用、
手工paper-cycle或推远端。此次是“测试完成，验收未通过”，不是整平台READY认证。
详细覆盖、首跑与补跑、未通过业务和下一轮优先项见Platform
[全站收据](https://github.com/YIBOWAY/ai-quant-platform/blob/main/docs/receipts/2026-09-13-full-functional-e2e.md)。无自动NEXT。

### 13.53 研究进度同步、超时恢复与Longbridge使用（2026-09-15）

主人要求先同步新增进展，再推进仍适用的建议，并积极使用Longbridge。
现行成对冻结与增量目标、日终估值和观察分态已经部署，本轮不重复；9/14研究重整仍为候选设计依据。
新增Futu只读超时与瞬时断连共享有限重试预算；intake增加sync-report全量摘要，带完整终态、
验证身份、分组拒绝原因和稳定digest，纯读且不调用reconcile。17项正式账本交叉核对一致。
Platform117项、HQA安装器6项通过；SPY短窗实际取数成功，不等于自然模拟周期已验证。
Longbridge权限重查并刷新NVDA14/14、AAPL13/14公司资料，公司比较可读；历史额度和期权报价仍受限。
本地团队文案补充对账与来源绑定的公司研究调用；Computer Use启动失败，云端采用未证实。
当前提交/发布身份、已有WIP与未完成的大范围统计/执行改造见
[本轮收据](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-09-15-research-progress-and-longbridge.md)。未手工paper-cycle或推远端。

15:16后按主人要求再次同步：本节补丁已由§13.55随网站批次发布，安装态sync-report与Skill一致，
相关五组153项测试通过；旧“待发布”状态已在原收据校准。本次无需产品补丁或重复发布/重启。

### 13.54 全站功能修复与完整复测（2026-09-15）

主人要求修复9/13全站检查发现的问题并做完整测试。本轮不重做Longbridge接入，不新增研究，
不修改正式历史记录或手工模拟周期。Platform源码修复已本地提交`e08dba69`；研究成果绑定、
期权单位/数量/费用、缺行情估值、日报展示、Hermes运行控件、只读/断连状态均有对应修复。
试验账补齐研究完成时登记与跨进程读写锁，不改DSR数学/阈值或历史重判。

HQA整套1976通过/4跳过，跨仓路径项另补1过；Platform非PG整套4104通过/0失败，
12项宿主依赖跳过已在现有Qlib/RD-Agent隔离镜像补过，8项旧UI预期失败分列。
前端822项单元、类型、lint和生产构建通过；PG238项与5项派发、备份恢复及清理全部通过。
浏览器10批213通过/1失败/24场景跳过，剩余生产导航RSC偶发取消尚未定位，不能称全站全绿。
24次场景跳过的6个唯一用例均已在normal执行；有限取消诊断成功不替换原无探针失败。
PG旧245门对应40退役、33新增，`6183f7df`固定现行238个必要节点逐项检查，不能用其它测试凑数；
原异常/权限/覆盖/备份恢复/清理门不动。`71b1212a`补物理同聊链的自动模拟与幂等重放断言，未改业务。

原失败和最终计数都保留在[Platform收据](https://github.com/YIBOWAY/ai-quant-platform/blob/main/docs/receipts/2026-09-15-functional-repairs-and-retest.md)。
尾部界面修复、25张审核基线与完整浏览器记录已本地提交`a4fc35bf`，未解释的导航取消仍保留为失败。
本节为源码与隔离验证记录，日常站点更新尚待单独确认；没有推送远端，没有正式补账或补跑周期。
其它Agent既有HQA硬化WIP与规则文件保留，未打包。无自动NEXT。

### 13.55 主人确认本地发布与实站验收（2026-09-15）

主人明确选择“更新本地网站并验收”，包括此前待发布的Longbridge/研究摘要补丁。
Platform镜像c92eee8a→a4fc35bf，HQA镜像139a5a8→1ed2d48，仅本地fetch/ff。
两份运行CSV哈希不变；没有迁移或依赖变更。镜像构建成功后只刷新backend/frontend，
从镜像安装既有HQA脚本/Skill及不带worker选项的intake更新；保留Hermes、代理、connector与定时任务原进程。
backend/frontend健康、有效纸面安全与chat_write_ready通过，BUILD_ID=jg_68xeiykUy6xUJohe7J。
安装态只读sync-report返回17作业，未触发研究或对账写入，cloud_acknowledged=false。

真实Chrome检查了工作台/搜索、公司财报与来源、策略原指标及深链接、账户与日报、
美股/亚洲研判、期权保存记录、新闻/设置与390px手机菜单/对话抽屉；没有发送测试消息或操作策略/账户按钮。
现金、可用现金、已实现盈亏、持仓数量与成本的所选API字段前后一致。
结果页两次实站导航一次完整结束、一次HTTP200后ERR_ABORTED，不能撤销前轮失败；
首页部分策略名称仍通用，期权快照需要更新，均保留实际状态，不追加数据扫描或改造。

详见[发布收据](https://github.com/YIBOWAY/ai-quant-platform/blob/main/docs/receipts/2026-09-15-local-web-deployment.md)。
网站已更新，不代表所有稳定性检查通过；未推远端、未补周期或正式修账。无自动NEXT。
