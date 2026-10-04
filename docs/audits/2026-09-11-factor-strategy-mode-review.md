# 因子与策略研究模式复盘

核验日期：2026-09-11，约 10:56–11:03 +08。本次为只读复盘与 Grok 内容下载同步，没有修改研究 policy、Bot 指令、调度、策略或账户。

## 结论

当前系统已经具备真实的提案接收、固定策略验证、自动质检和模拟启用能力。Grok 原生续研也确实在运行。尚未建立的是一套能持续回答“这个研究值得怎样使用”的决策过程：开放研究不断新增课题，本机只支持窄范围适配，结果回传不完整，自动启用不要求相对基线有增量，模拟观察又存在行情失败。

保留自动化和开放探索是合理的；下一步应优先补齐本机状态回传、增量评价和观察可用性，并使云端筛查定期收敛到数据或策略决策。不能用 5 份提案判断 Grok 永远挖不出因子，也不能把持续发布历史收益摘要当成 alpha 生产能力。

## 现场状态和同步结果

证据目录：[review-2026-09-11（local artifact not published）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。这是本次获取的快照，不是云端持续镜像。

| 项目 | 本次实证 | 结论边界 |
| --- | --- | --- |
| Grok 续研 | “持续研究推进”开启、每 15 分钟；UI 最近 20 条记录均为定时运行/成功，从今天 03:40 至上午，含 08:02、09:04、09:23、09:31、09:50 | 证明多轮自然触发，不能证明每个 15 分钟均准时或每轮研究正确 |
| Grok 群进度 | 最新读取到 10:57:37 的 DivInit / DivOmit / ExchSwitch 结果；下一题 ShareRepurchase / Tax / ShareVol，消息标注 active=true、不投递 | 当前研究状态来自可见群消息，未独立读取最新云端 STATE/QUEUE 文件 |
| 云电脑 | 本次 Computer Use 成功连上云桌面，画面为空闲桌面 | 没有查看后台进程；桌面不动不能判断后台停止 |
| 审批提示 | 总监侧栏曾显示“需要批准：Fix paths and run DelLTI study”；打开历史消息是今天 05:34 的已过期卡 | 此后仍有多条自然成功和新群结果，不能据此认定整个团队被卡住；未批准或重放该命令 |
| 日结附件 | 已下载原始 HQA-日结-2026-09-10.md，6845 bytes，SHA256 db16112e48cd94ff868ae3d11d98673b36fdacfbf43027c6ba19050f432803d7 | UI 预览一度显示“无法读取文件”，磁盘原件实际完整可读；未把预览错误当成下载失败 |
| 本机 intake | 5 jobs：1 completed、4 quality_rejected；无 queued/running；最新作业结果仍为 09-10 10:12 +08 | Grok 今日云端研究没有变成本地新提案 |
| intake policy | enabled=true、auto_enable=true、max_proposals_per_day=null；并发 1，worker 间隔 300 秒 | 解除上限是主人既有明确选择；本次保持原值 |
| 新模拟仓 | private-identifier-017，running，现金 [私有金额省略]，lots=[]，executions=[] | 只建立了一个空仓模拟版本，尚无成交收益 |

Grok 的新云端数字仅作为报告内容同步，未独立重算：OScore（08:05）年化 25.57%、Sharpe_rf0 0.941；NetPayoutYield（10:37）23.28%、0.964、最大回撤 45.69%；DivOmit（10:57）17.79%、0.820。它们使用公开 OP 多空序列，窗口主要为 2015–2024，不能与本地 24 股只多策略直接比较。

已同步：日结原件、群消息快照和截图、总监消息、例行任务配置/运行历史、云桌面截图、本机 capabilities/list、策略详情、分账户详情、观察日历和自然周期日志。未同步：全部 cloud-studies 的原始数据、代码、PRE_REG、REPORT 和最新云端 STATE/QUEUE；因此不宣称完成全部云端实验的可复算归档。本次没有向 Bot 发新消息或改变它正在研究的问题。

## 对 Grok 报告的核对与补充

### 1. 两种研究确实分开，但本机适配这条链已经走通过

开放研究可以覆盖财报、事件和多空组合；正式 intake 当前仅支持固定 24 股、OHLCV 日线、月度 Top5 只多、rank 等权、最多 2 个基线加 1 个公式。

真实路径是 Grok 提案 → 本机 hqa-research-intake wrapper → Platform external_intake worker → 固定 definition 的验证/质检 → 新增强版本模拟分账户。Hermes 品牌下的这条专用入口并不要求先创建一段 Hermes 模型对话。不能把云端研究全部理解为已经进本机；也不能说这条适配路径完全没有通，因为首个自动分配收据真实存在。

固定策略定义绑定公式、方向、权重、股票池、执行日历和成本，是本次更新的实质进步。但“可接收白名单新公式”与“可接收任意新策略”仍有很大距离。

### 2. 增量价值没有成为自动启用条件，且信号诊断已有更直接的反证

外部 intake 的 should_enable 只检查 policy、是否本作业新建并验证、激活资格和 validated 状态，没有读取 baseline 与 augmented 的差异。策略验证检查双引擎、信号诊断能否生成、DSR、成本和已有仓相关性，没有设置信号质量数值或增量门。

| 首个提案，同一历史窗口 | 基线 | 加 near_high_252 |
| --- | ---: | ---: |
| 年化收益 | 23.1566% | 20.9099% |
| Sharpe | 0.93597 | 0.91284 |
| 最大回撤幅度 | 33.0137% | 31.9264% |
| 总换手指标 | 236.8217 | 251.4879 |
| 全组合 Rank IC | 0.002644 | 0.002494 |

相对基线，收益、Sharpe 与换手变差，回撤略改善。因此不能称增强版“各项都更差”，也不能称已经证明值得增加一个因子。

本次从正式策略详情进一步读到：新增 near_high 组件自身全段 Rank IC 为 **−0.01453**；同样本删去此组件后，组合 Rank IC 从 **0.002494** 升到 **0.004354**，增量为 **−0.001860**。组合在 2025–2026 回顾测试段 Rank IC 为 **−0.03132**。这些是已有历史诊断，不是本次新跑实验。删一因子分析明确只算信号增量，没有重算组合净收益，不应混为另一个组合回测。

“增强版 Sharpe 或 IC 有一项提高就自动挂”仍太宽松，容易挑选恰好改善的指标。合理设计是在实验前声明它要改善什么：选股预测、成本后收益、回撤或组合分散；在相同样本、成本与基线下检验目标，并规定其他重要指标允许退化的范围。现有仓不因此被自动撤销，本轮没有做策略取舍。

证据：[external_intake.py:662](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/research/external_intake.py#L662)、[strategy_library.py:580](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/research/strategy_library.py#L580)、快照 live-strategy.json。

### 3. 双引擎证明的范围应准确描述

当前 factor_blend 的 definition_qlib_replay 明确不重算因子和选股信号。Platform 保存目标持仓，Qlib 使用相同输入和目标，通过原生 Exchange/SimulatorExecutor/Position 独立执行，再比较净值、成本、权重。

这是有价值的执行和记账一致性验证；因子表达式求值、选股目标和静态股票池中的共同上游错误，不会因净值近乎一致而自动被发现。strategy_signal_validation 又使用保存的分量与分数做 IC/Ridge 诊断，它也不构成独立因子重建。建议保留这一验收，同时增加少量有手工可算答案的公式/时点样本和独立信号重算证据；无需再堆一个仅复用同样输入的模型评委。

证据：[definition_qlib_replay.py:1](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/research/definition_qlib_replay.py#L1)、[strategy_signal_validation.py:1](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/research/strategy_signal_validation.py#L1)。

### 4. 已有自然观察尝试，但行情失败，月度空仓也不能靠等一晚解决

验证产物中的 forward_status=not_started 是验证时固定写入的字段，不是实时模拟状态。

| 新仓 signal_date | 实际记录 | 对执行的含义 |
| --- | --- | --- |
| 2026-09-09 | generated，reason=not_rebalance_session，空目标和订单 | 月中启用，按现行定义不首次立即建仓 |
| 2026-09-10 | data_unavailable，Futu US.AAPL 网络中断 | 自然处理已尝试，无法得到数据 |
| 2026-09-11 | data_unavailable，同样的 Futu 网络中断 | 行情可用性问题再次出现 |

自然日志还有 09-10 22:37 的 data_unavailable、0 fills。当前 cash=[私有金额省略]、无 lots、无 executions，确实还没有投资表现证据。观察日历显示全项目累计 17 个 observation days，其计数包含数据不可用的运行，也覆盖既有其他仓，不能归到这只新仓或当作 17 天有效收益。

monthly 调仓判据是信号日与下一个交易日跨月。因此新仓要等待下一次月界交易机会，不是下一个普通观察夜就一定会买入。是否增加“首次建仓规则”必须作为新策略契约决定，不能为制造成交而临时运行或补跑。应先让行情失败、非调仓、空仓、实际持仓天数和有效净值天数分别可见。

证据：live-sleeve.json、live-calendar.json、paper-cycle-natural-receipts.json；[strategy_runtime.py:72](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/research/strategy_runtime.py#L72)。网络中断的具体根因本轮未进一步诊断，不推断为某项代理或凭证故障。

### 5. 0.7 当前是组合共动限制，不能直接解释成公式重复

_max_hung_correlation 比较候选和已有 hung 策略的日收益，优先按日期对齐，没有先剔除市场或行业暴露。HQA-20260910-01 增强版年化 18.11%、Sharpe 0.931，比它的基线 14.14%、0.819 提高，DSR 与成本通过，但因相关 0.766177 被拒。

这个结果说明它不满足当前组合分散规则；不能据此断定公式相同或毫无信息。研究层应另看组件相关、共同风险调整后的贡献与现有组合的边际改善，正式 0.7 门本轮保持不变。

证据：[assistant_remote.py:614](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/execution/assistant_remote.py#L614)、intake-list.json。

### 6. DSR 不是所有云端搜索的统一防护，次数上限也不是首要修复

已启用 near_high 在当时本地收据的 DSR=0.957378、n_trials=18，门槛为 0.95。trial family 由本地账本中同一 universe digest 筛选；策略库还会录入同股票池的既有可用 study 结果，包括表现不佳的结果。

它不会自动计入全部云端 OSAP 统计、看过的公式卡或其他股票池实验。不能据此保证“无限研究只会全拒，不会误选”；也不能用本地 n_trials 声称完整覆盖了全链路选择偏差。DSR 数值同时取决于收益分布和 family 分布，不能简化成每加一次就固定扣分。

主人已经明确要求解除每日次数限制。当前无排队积压，今天也没有新 intake；没有证据表明把 null 改回每天 1 条就能改善研究。更应管理每个机制的参数搜索预算、数据/试验身份、重复计算和事后选优；连续发现可以保留，正式投递与晋级要由证据决定。

证据：[trials.py:378](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/research/trials.py#L378)、[strategy_library.py:381](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/research/strategy_library.py#L381)。

### 7. 今日云端主工作是已发布收益序列筛查，尚不足以称完整机制复现

下载日结直接说明：多数 OSAP 课题读取 202510 发布的 OP LS 序列、ret/100、取 2015–2024 窗口，未进行 Compustat/CRSP 作者级重建。今天上午群里也反复写“本地宽表缓存”。

官方数据页分别提供已算好的多空收益和股票级特征，主数据目前到 2024 年末；官方 FAQ 说明不同组合构造会显著改变结果。因此，复算已发布序列的收益/相关与从原始字段重建一个可下单策略，是不同证据层次。[OSAP 数据](https://www.openassetpricing.com/data/)、[OSAP FAQ](https://www.openassetpricing.com/faq/)。

这些统计有助于缩小研究范围，但还有三项缺口：各效应的发表后窗口需逐项绑定发表日期；2015–2024 统一窗口不能自动算全都发表后；对当前 2026 市场的持续性没有覆盖；对基本面策略的 PIT 字段、披露时点、退市与成本没有本地实现证据。Grok 的日结称“15 个独立机制审计”，其中多个仍属同一经济机制家族，也不等于 15 次独立统计试验。

来源 URL、hypothesis 和 adaptation_note 在本机保留，但 provenance_verification 明确为 submitted_not_independently_fetched。白名单保证可计算范围，digest 保证身份绑定，它们没有独立确认引文支持该假设。应给进入重要决策的材料补原文摘录位置、实际数据/源码版本和复核结果。

### 8. 云端日结与本机事实已经发生漂移

09-10 日结的“实际 Hermes 编译/验证（今日新增）0”与其备注“今日云端课题均未投递”使用了不同计数范围。当天本机存在 HQA-20260910-01，10:09 入队、10:12 验证终态 quality_rejected；日结仍引用 budget_exhausted 历史收据，并写“今日未重投”。正文虽然承认当时 Mac 不可达、引用旧缓存，但没有完整带回这个已完成作业。

这不是发现能力问题，而是结果回传和汇总范围问题。“Hermes 已同步”在群里有时只表示发到了名为 Hermes 的群，不能由此推断已同步到 Platform 研究账。

建议由本机已落账事实生成轻量清单，至少包括 proposal/job ID、更新时间、终态、拒绝原因、definition/candidate/sleeve ID，再和云端清单对账；离线时带上 last_synced_at 并显示未知增量，不用旧成功数覆盖全部历史。同步失败无需重做研究。

### 9. 七角色不是七重独立保证，也没有必要先删成三个

当前 TEAM 配置是前六角色主群、独立质检私聊，且按需调用，不是七 Bot 强制串行同群。官方“创建群选择 2–6 个 Bots”的说明不能用来证明现配置超限。[Grok 协作文档](https://docs.x.ai/grok-bot/chat-and-collaboration)。

共享模型与目录意味着没有权限隔离，角色名也不保证统计独立。但不同实现、盲读原始数据、检查冻结材料与单独重算，仍然能增加证据。关键是有没有复核动作与独立输出，而不是先把组织图从七个框减成三个。本次只核了群、总监和日程，没有逐个审核所有角色当前持久配置，不能声称每一轮都获得了独立复核。

## 建议的研究与使用方式

保留一个持续开放的假设入口，同时把成果明确标成四个状态：公开序列筛查、原方法可复现、当前系统可实现、固定版本已开始有效前瞻。状态升级依赖相应产物，避免所有内容都叫“完成研究”。不要求所有课题最终进入模拟盘。

每个机制的研究应回答一个决策问题，例如“它能改善当前组合的什么弱点”“什么数据足以否定它”“值不值得建设这个数据字段”。同一张公开宽表的指标计算适合一次批处理，Bot 应把时间用于核方法、解释失败、追查数据缺口和设计下一项验证，而不是每十五分钟换三个列名再写一段排名。

发现来源可以来自论文、开源实现、市场观察和系统实盘外的错误分析。没有证据保证个人直觉天然不拥挤，也没有证据证明 LLM 只能做文献助手。应比较可证伪性、获取数据成本、原法可复现程度和实际增量，持续保留失败记录。

优先顺序：

1. **观察与对账**：定位重复 Futu 数据失败；让云端日结读到全量本地终态；在界面区分已分配、等待调仓、数据失败、已持仓、有效收益天数。
2. **晋级依据**：同样本的基线比较接入自动决策；预先声明增量目标；补上公式/时点的独立检验；通过验证但增量未成立的版本保留研究结果。
3. **研究收敛**：云端宽表批量筛查后选少数有明确下一步的机制；保真可实现的提交，缺字段的形成可估算的数据建设任务，已否定的归档，不继续变参追分。
4. **外推证据**：当前静态 24 股只支持这个选池的历史结论。新增 PIT universe 或其他预先冻结的验证范围时应单独记录版本；现有历史窗口已被多次查看，不能换名成为真正未见样本。后续自然数据才是这些冻结版本的前瞻证据。

本次评价不支持降低 DSR/相关/成本门，不支持为产生效果手工运行模拟周期，也不支持直接用云端最高 Sharpe 决定新增模拟版本。更高的提案通过率本身不是优化目标。

## 核验范围与未验证项

- HQA source/mirror HEAD 均为 70db05332f68b04d87190c8db242c3c902405750；Platform source/mirror HEAD 均为 83dc5d31f67e82d5c61f92f5d8a2c849599fd736。工作区已有大量 WIP，保留未动。本次审核的 7 个关键 Platform 文件 source/mirror SHA256 完全一致。
- 正式 frontend :3001 和 backend :8765 的进程 cwd 指向部署镜像；从正式同源 GET 读取策略、sleeve、观察日历；intake 用已安装 wrapper 的 capabilities/list。
- 验证采用源码追踪、实际 CLI/HTTP 只读收据、自然周期日志、Computer Use 文本/截图和日结原件检查。没有改产品代码，没有新增测试、重跑回测、调用研究 provider 或手动 paper-cycle。
- 未独立重算云端原始数据/代码，未完成云端全部目录下载，未判定 DelLTI 过期审批的执行结果，未定位 Futu 网络失败根因，未观察到新仓成交收益。本报告不会把这些缺项写成已通过。
