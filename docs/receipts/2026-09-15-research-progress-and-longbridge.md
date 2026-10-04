# 研究进度同步、超时修复与 Longbridge 使用

> **最新核验（2026-09-15 15:16起 +08）：本页两份产品补丁已随后续网站更新发布，安装态sync-report可用，无需重复发布或重启。** 当前Platform source/mirror为`bb010de3`，HQA source/mirror为`227347b`；后文上午的待发布措辞仅保留当时记录。详情见本页末节及[实际发布收据](https://github.com/YIBOWAY/ai-quant-platform/blob/main/docs/receipts/2026-09-15-local-web-deployment.md)。

以下为上午11:14起的实现记录，当时尚未部署；Longbridge能力检查与公司资料刷新已实际执行并写入现有正式公司研究快照。

产品提交：Platform `e7fb6820`（5个文件，超时恢复、sync-report与测试）；HQA `e5ef624`（7个文件，wrapper、Skill、团队文案与runbook）。其他并行WIP未纳入。上午完成实现与验证后曾请求发布确认，随后发布已在另一批获得明确确认并完成。

## 先核对的进度

开始时 HQA source/mirror 均为 `139a5a8`，Platform source/mirror 均为 `c92eee8a`。
HQA 保留原有硬化 WIP；Platform 初始产品代码无未提交改动，后续观察到新的前端产品改动，视为其他正在进行的工作，未覆盖或打包。

| 9/11建议 | 当前核对 | 本轮选择 |
| --- | --- | --- |
| 增量目标接入自动启用 | 9/11已部署成对冻结evaluation和increment_objective，新增强版本需同时通过自身质检与增量条件 | 不重复实现，不回头改判旧仓 |
| 观察状态、日终净值 | 9/11已部署估值、本金归因、日历计数区分与22:35日程 | 保留既有实现；检查近期实际运行 |
| Futu可用性 | 先前重试覆盖瞬时断连，未覆盖返回的Connect timeout或抛出的TimeoutError | 实现共享有限重试预算 |
| 云本结果对账 | 有list/show和文案要求；没有紧凑完整的机器对账摘要 | 实现sync-report，区分生成和云端接收 |
| Longbridge | 9/12–13已部署provider、公司研究页、Hermes同源工具及来源约束 | 实际调用现有能力，补研究角色的主动使用指引 |
| 宽宇宙、残差诊断、试验族、统计门 | 9/14候选计划已详细讨论，README仍指定OP现行计划；未变成已实施事实 | 保留后续研究工作，不用候选计划自动替换现行准入规则 |

正式intake本轮读到17 jobs：1 completed、16 quality_rejected；没有新增获准模拟仓。
观察日历读到9/14缺席、9/15已有记录；累计真实成交观察3天、calendar_run_day_count=19、data_unavailable_day_count=8。
这些是全项目日期统计，不等于Grok新仓已有3天有效收益。全站9/13 E2E的红灯仍以原收据为准，本轮未重新认证全站。

## 本轮实现

### Futu只读取数超时

`data/providers/futu.py`把以下两种遗漏纳入既有短退避：SDK返回的provider_timeout（包括Connect timeout）和调用抛出的TimeoutError。
超时与瞬时断连共享transient_max_retries，默认最多重试2次、每次等2秒，不各自重复扩张预算；已有权限不足、无效股票、限频路径保持原规则。
不改策略规则、执行计划、调仓时点或数据源，不恢复历史BLOCKED计划，也不补跑周期。

三个新增反例在修复前全部失败：返回超时后恢复、异常超时后恢复、断连与超时共享预算。修复后provider整组34项通过。
9/15 11:27以新源码实际只读取到SPY 9/14日线1行。这证明当次接口可用，不证明未来自然周期稳定，也不是正式模拟运行。

### 全量对账摘要

新增 `hqa-research-intake.sh sync-report`（需要发布新Platform CLI及HQA wrapper后，安装入口才支持）。
输出全部作业，包括job/proposal、原status和outcome、evaluation/validation身份、各variant的blockers、candidate/sleeve、增量判定。
`record_sha256`绑定每项规范化记录，`content_sha256`排除生成时间；输出ledger_root以识别实际读取的账本。
云端按job_id+record_sha256处理变化并自行记录接收时间；`cloud_acknowledged=false`明确本机生成不等于送达。
摘要不读取当前账户、不获取行情、不运行reconcile、不更改状态；损坏账本报错，不假装空清单。

已使用新源码CLI显式绑定正式镜像数据目录，摘要17项与旧安装list的job/status/outcome逐项一致。
首次开发smoke误用了source默认空目录，交叉计数检查立即失败；随后显式绑定正式目录，并把ledger_root纳入输出，未把空清单当正式事实。

也修正了一个文档误区：`reconcile ID`虽然不直接执行回测或资金调用，但会写恢复状态并可能让worker继续未完成任务，不是日结纯读工具。

### Longbridge主动使用

已有`hqa-company-research.sh`覆盖公司、财报三表、业务构成、估值、新闻公告、分红公司行动、预期评级和内部人交易。
本轮更新本地intake Skill、研究总监、持续研究/日结文案与runbook：遇到相关问题先show/section；授权的最新查询refresh一次；同业资料compare；保留snapshot_id、来源、抓取时间与缺项。
日结只读已有资料，不因汇总启动refresh。当前财报仅用于机制与数据需求，pit_backtest_ready=false时不回填历史。

这类公司研究已在正式产品可用；本轮更新的intake Skill与Grok文案仍待发布采用。

## Longbridge实际结果

CLI版本0.28.5。11:14对NVDA.US有界能力检查：

| 能力 | 本次结果 | 合适用途 |
| --- | --- | --- |
| Futu报价与Longbridge报价 | available | 交互行情；显式备用来源与交叉核对 |
| Longbridge最近已收盘日线 | available | 近期技术观察、后续独立数据积累 |
| 指定日期历史日线 | quota_exceeded | 当前不能据此建设完整长区间回测输入 |
| 季度财报 | available | 经营质量、增长、现金流和机制筛查 |
| 期权到期日与行权价列表 | available | 合约目录查询 |
| 期权报价 | permission_denied | 当前不能代替期权价格、IV与Greeks输入 |

官方也分别说明历史K线访问额度与OpenAPI报价权限；它们不由CLI安装状态保证。
[历史K线文档](https://open.longbridge.com/docs/quote/pull/history-candlestick)、[最近K线文档](https://open.longbridge.com/docs/quote/pull/candlestick)。

实际刷新：

- NVDA.US：available，14/14章节；snapshot `7bc659f63f17549c416282c619eaa75c9caaebb8863eb89aff109aeb72d88013`，03:19:04Z。
- AAPL.US：partial，13/14章节；snapshot `9afb0552c475e19060bc719f1c146ccbe3aa8b08af29b3f08939e4267c64d7b3`，03:19:28Z。insiders章节provider_failed，其余内容保留；没有隐藏失败或整体重复刷新。
- 已调用compare NVDA AAPL，返回两个来源绑定的快照。财报期不同，不据此做简单优劣排名。

页面入口：侧栏“公司研究”→输入NVDA/AAPL→概览、财务、事件与观点、数据来源；“公司对比”使用已保存快照。
当前公司事实可帮助挑选研究机制，却不提供当年成分、首次披露或修订历史的完整PIT证据。
冻结回测/模拟仍使用原Futu数据协议；不将Longbridge forward标签冒称Futu qfq，也不混拼同一段历史。

## 验证与证据

证据目录：`output/grok-bot-team/progress-2026-09-15/`。

- Platform：`python -m pytest tests/test_data_futu_provider.py tests/test_external_intake.py tests/test_intake_evaluation.py -o addopts='' -q`，117 passed；1条既有pandas空值比较FutureWarning。
- HQA：`./.venv/bin/python -m pytest tests/test_install_research_intake.py -q`，6 passed。
- 受影响Platform文件Ruff通过，限定diff whitespace检查通过。
- `sync-report`测试覆盖：空环境不初始化、全部拒绝结果可读、无私有材料正文泄漏、文件字节不变、摘要稳定、账本损坏报错。
- 本轮没有产品UI改动，未重复全站浏览器/E2E或全仓测试；HQA venv未安装Ruff，未把该命令不可用说成检查通过，HQA修改的wrapper以bash语法/安装器测试核验。

Computer Use本轮两次返回 `Sky Computer Use native pipe startup failed`，未读到新的Grok UI，也未修改云端角色/routine。
本机账本与公司数据已同步；不能把本地文案准备或生成清单说成云端已采用。

## 上午收尾时的未完成项（第一项已随后完成）

1. 将经过检查的限定代码与wrapper/Skill发布到本机部署镜像，后端加载新provider；不打包其他并行WIP，不运行paper-cycle。
2. Computer Use通道恢复后，更新Grok总监/续研/日结持久配置，并观察一次自然读取sync-report的接收记录。
3. 到下一个自然周期核对超时恢复效果；已BLOCKED计划的恢复、MISSED_WINDOW、冬令时日程余量另按最新设计实施，不能称本次provider重试已解决。
4. DSR族、残差/主动收益、独立信号复算、宽宇宙与PIT数据仍需单独的实验和切换证据；没有改阈值、暂停自动启用或为通过率重测旧公式。

上午收尾时：源码补丁与本地配置文本已提交、可审阅，当时尚未部署；公司资料和能力检查已实际更新。后续状态如下。

## 15:16后重新同步与发布必要性复核

主人要求再次同步最新内容、先判断是否需要调整再考虑发布。本次没有执行fetch/ff、安装、构建或重启。

- 后续正式发布已包括`e7fb6820`及`e5ef624`；当前两仓source/mirror分别相同，HEAD为Platform `bb010de3`、HQA `227347b`（含后续文档提交）。发布产品版本分别是`a4fc35bf`和`1ed2d48`，没有将文档HEAD冒充重新启动版本。
- Futu provider、external_intake、external_intake_cli从原补丁到当前HEAD没有代码差异。它们以及后续修改的trials模块，source与mirror文件SHA256一致。
- 已安装wrapper和intake Skill逐字匹配镜像模板展开内容。直接运行安装态`sync-report`退出0：17作业、16质量拒绝、1完成，`cloud_acknowledged=false`；仍不能推断云端已读取。
- backend PID46783、frontend PID46896的cwd均指向正式镜像；BUILD_ID=`jg_68xeiykUy6xUJohe7J`，与实际发布收据相同。正式同源health为ok，数据库/OpenD可达，chat_write_ready=true；paper-only边界保持。
- 正式公司研究GET可读NVDA上午的14/14快照`7bc659f63f17549c416282c619eaa75c9caaebb8863eb89aff109aeb72d88013`。本轮未再次采集长桥资料或重复探测权限。
- 后续试验账变更补齐研究完成登记与跨进程锁，未改变DSR数学和阈值。重新运行Futu、intake、成对评价、research_trials、OP0k登记约束五组测试，**153 passed，1条既有pandas FutureWarning**，5.63秒。没有重跑无关全站测试。
- 源码已有更大范围的研究展示、期权单位/数量、缺行情估值、Hermes控件与响应类型修复；完整测试与实站的已知导航ERR_ABORTED仍以各自最新收据为准，本轮不重述为全站通过。

结论：原补丁仍适用且已经发布，本次只修正文档状态，不增加产品代码或重复请求发布。余项仍为云端接收/自然观察证明、单独的执行计划恢复与研究统计改造；既有导航取消和通用策略名称问题另有明确记录。

现场证据：`output/grok-bot-team/progress-2026-09-15/recheck/`，包括源码/镜像身份与hash、安装态摘要、健康、观察日历、公司快照和153项聚焦测试日志。原上午证据不覆盖、不改成下午结果。
