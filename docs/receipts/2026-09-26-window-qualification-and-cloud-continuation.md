# 09-26 新窗口资格与云端研究续接

状态：本批实现、真实隔离验证、云端修正及本地发布完成，整体仍为 PARTIAL。沿用09-23与09-25已验收工作，不重做全项目审计，不把新统计字段或资格通过说成已找到alpha。Platform源码和部署镜像均为5433ceb4，实际后端已重载。

## 本轮解决的缺口

原正式资格recipe只覆盖截至09-24的固定输入，不能自动证明09-25及以后输入。新增 `admission_window.py` 复用现有研究冻结、随机对照和实际回测引擎；由原 `admission_qualification_flow.py` 在真实双引擎验证后接入，依次生产数据、审核、消费者资格。模块不授予资金。

窗口绑定完整准入代码身份、固定评价上下文、价格摘要和生成器源码；相同代码/输入的基线与增强版本可共用，代码或行情变化会产生不同身份。固定500组随机计划由代码重建，消费者冷审逐组重放真实引擎，核净值、成交、费用、订单、持仓、现金及试验身份。输入和全部产物进入结束前的完整性复核。已完成原件被改动会拒绝；已登记中断保留原目录，在同一方法下用新目录恢复，不能换参数或删失败。

本次自动范围仍明确限定24股加SPY、原起点/日历/月调Top5/次日开盘/1bp+5bp。它是对现有工程范围的诚实验收，不解决研究股票池的代表性问题，也不将该配置包装成所有论文的默认方法。不同股票池、权重算法、原OSAP数据与未来资金范围另按原标准验收。

## RankIC次要推断

在原27对象×3期限的全部81格上派生RankIC均值的时间序列HAC推断，保留原方向、NaN位置及月频重叠口径。原Pearson主终点与原卡不改，不重复回测；Holm与BY仍使用既有实现。

次要RankIC族Holm留下1格、BY为0格；该格是既有 `paper_reversal_momentum_proxy_v2:h1`，均值0.013429、Holm校正p=0.041807。它在原Pearson主终点未通过，不能挑次要指标宣布新alpha。两族分别校正不代表合计162项的整体错误率已经得到控制；联合cluster和行业中性仍未完成。

完整81格、输入身份、统计口径、首次开发失败与独立数值核对见[RankIC收据（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。本轮侧车尚未接入正式页面，不冒称新增页面指标已上线。

## 真实新输入的证据边界

从现有Futu只读价格入口取得2015-01-01至2026-09-25完整25标的，共73750行；不是给旧复权序列拼一行。价格SHA为 `125e06866c1a6f339384a76f43014c9d8e2a15ece39dad26b7871ee0a22bd12a`。随后独立只读检查日历、重复、OHLCV、25份来源缓存及合并文件全部一致。

原采集程序因写守卫拒绝一次 `/dev/null` 打开而退出1，失败结果原样保留。独立数据审计退出0只证明已保存数据可核验，不能把采集程序改写为成功。允许写路径留下106个唯一位置，均在隔离目录；原始允许写事件总次数没有记录，保持未知。详见[新输入说明（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。

## 云端配置保存与自然采用

Computer Use已恢复并访问实际Grok Bot桌面。原总监持久描述仍带旧09-20等待限制，已按当前授权修正，并保存、重开比对13段一致。原日结和续研任务分别在13:41、13:45保存；日结当场全文回读，续研因锁屏中断，在主人解锁后15:01重开全文13段一致。

原任务ID保持：日结 `private-identifier-018`，续研 `private-identifier-019`。界面确认两者仍启用、日结每天18:15；续研界面显示“自定义计划”，原生更新响应报告原cron `CRON_TZ=Asia/Shanghai 12,27,42,57 * * * *` 未变。没有按旧快照改回整刻或重建任务。ID及完整cron来自原任务更新响应，正文与启用状态来自重开后的实际界面，证据层分别保留。

仅保存提示词不等于自然采用。Grok随后指出13:57后的几轮仍受状态文件中 `waiting_owner` / 等dry-run标记影响；15:02已要求仅纠正云端三个状态文件的过时暂停理由，保留具体阻断、失败和历史，按原日历继续，不立即启动研究或模拟周期。修改前后原件、后续自然记录和09-25现存日结附件已实际下载并独立核验，具体分层结果见下文。

## 检查与身份

- 本次原始基线76项通过；新增接线先11项失败、修后通过，失败日志保留。
- 共享接线首次2失败/87通过，属于新增校验改变旧错误顺序；修复后91通过，原测试断言未改。
- 最终核心 `21332d43672a343cd402bd90a2db8f493c8d1271ffbce91ffb4163d7f65fb3a8`：132项聚焦检查通过，0跳过，13.738秒，退出0；Ruff通过。
- 独立窄审90项通过，0跳过，9.66秒；[审查记录（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)不把单元测试当真实500结果。
- 额外原有指纹/桥接/替换/外部intake/自然信号回归169项通过，0跳过，127.178秒，退出0。范围不合计成全仓通过数。

所有本轮证据在[evidence/phase3-continuation-20260926（local artifact not published）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。没有资金常量、policy或原验收阈值修改，没有手工正式作业/模拟周期、实盘、推远端或迁移。

## 真实执行的边界

真实隔离owner完整复制当下正式试验账和比较仓，用已保存09-25输入走原生submit→run_once→双引擎→自动新窗资格。这是已有提案的工程复验，不冒充新增alpha假设或正式重投。原固定历史39族的误通过校准与当前owner完整族分别登记；正式新作业的资格生产与资金、自然交易仍是不同执行层。

## 15:13实际失败与修复

首轮 attempt-75rpez45 完成真实双引擎及两侧data/review资格，完整隔离研究账90→92、2个比较仓，provider新请求0。consumer生成前因 `window_source_file_missing` 停止；原flow误以为旧family-snapshot含trials目录，实际原校准账在旧control-root/families/source-trials.jsonl。driver退出0只是收据闭合，作业为failed、0组对照、两个v2均T0/not_evaluated，不能写成通过。

修复只增加AUTO owner recipe的显式 `calibration_ledger_path`，绝对路径、非symlink、实际原SHA均必需；生产前再次核验，并在交给消费者时剔除此生产字段，旧6字段证据合同不变。旧recipe不接受该额外字段，不向旧根补文件。真实原账40行，SHA `cb4f3939bd350636037a2c83d49447c5c17209e5770f4d3d71390cc4827f5628`，仍只作既定39可比族的校准来源。

四个新拒绝反例先失败后通过；修后69项通过/0跳过/10.232秒，独立28项通过/1.84秒，Ruff通过。新核心 `277a311ed1b60a37d008950caf10f207f8822df402370799788d962cfa7316a6`，旧21332运行目录、原driver字节与收据完整保留。

新 attempt-lk3mzu6p 已按该最终代码完整结束，实际结果见下一节；原生成500组全部成功、75.705秒的收据仅证明生成，后续冷审/全门/消费者另有原件。

## 最终真实新窗口验收

新run在15:11:08至15:26:50 +08执行，941.787856秒、exit0。两侧data/review/consumer均passed；真实500冷引擎复验通过，全门500可评估、0未知、0通过，单侧95% Clopper–Pearson上界0.00597355151634954。它只描述当前固定校准族，不是当前owner总体或未来alpha的误通过保证。独立复核5,926个owner文件摘要、4,628个校准输入摘要和compact33个原件引用全部一致。

真实PostgreSQL消费者原JUnit为266 passed、0 failed/errors/skipped，未使用正式数据库。500对照+1参考单独保存501校准记录；正式90条试验完整复制，真实研究两版本后隔离账92条、原90条前缀不变，当前可比族分别90/91，比较仓2。没有删失败缩小分母。

| 版本 | 双引擎与工程资格 | 策略准入结果 |
|---|---|---|
| baseline | accepted；data/review/consumer通过 | T0，DSR=0.00314887，dsr_v2_failed |
| augmented | accepted；data/review/consumer通过 | T0，DSR=0.18302891；声明增量、集中度、DSR、最大回撤及配对增量拒绝 |

增强版某些收益/Sharpe改善未抵消事前允许的回撤和换手退步，未改标准求通过。driver completed只表示收据完整，原job failed，两侧candidate/sleeve均None、0资金，provider新调用0、forbidden_calls=[]。原输入、源码、正式账和复制来源在运行前后SHA一致。

[紧凑收据（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md) SHA `82eac65370c576ace186cd88d761ca50f6ffade33a37518c4b7828edd274db3f`，指向全部原始PG日志、941秒run、原9MB receipt和失败attempt；不在文档复制巨大内嵌结果。独立复核结论已追加原[review（local artifact not published）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。

## 实际发布与正式边界

Platform本地提交/镜像为 `5433ceb40334af19e5306170d6f42f7412a2fc92`，核心277a311e。按A7在允许时间持worker→queue非阻塞锁快进镜像，没有编辑部署镜像源码。旧09-24 recipe已保留，替换为owner-only AUTO recipe，SHA `bf7d16f8d58aa32487ee373849ad8b8867c2c96c9937a665e8148c79cd35c0c1`，原始校准账路径明确固定。未复制隔离qualification注册或activation；后续自然新作业仍须生产自己的当前资格。

后端旧PID86776已退出，新PID42979实际从镜像启动，health=ok；新子进程从镜像导入window模块及core277a核合。第一次bootout成功后紧接bootstrap返回5/Input-output-error；核到旧PID与service已消失后，同一plist第二次bootstrap退出0并恢复。原错误日志保留；启动注销时间差与现象一致，但未将其当已独立证明的launchd根因。前端PID45867保持，本轮未改前端源码、未构建/重启，没有拿旧截图当今天的新页面验收。

15:35发布收据与15:37只读smoke已保存。正式policy仍enabled=true、parallel、auto_enable=false；AUTHORITATIVE_ENABLED=False，无activation。policy、完整trial ledger、book、两个原镜像CSV字节不变。已安装wrapper的sync-report退出0，55项=1历史completed/54质检拒绝，全内容SHA与云端09-25原sync一致。规则安装不等于自然新作业已经采用。

原Grok仓15:37真实GET仍cash[私有金额省略]、lots0、executions0；sleeve/lots/signals/executions与上轮原件完全一致，runtime_status明确configuration与signal均因strategy_algorithm_source_mismatch阻断、valuation=cash_only。最新实际自然paper日志为09-26 13:24:55 +08、0成交，旧定义仍失配。没有手工触发模拟、补历史交易、迁移、远端推送或配资。

## 云端原件、自然文件采用与来源更正

三份ZIP均通过Computer Use下载到本轮cloud目录，不执行包内脚本：

1. 状态修正包63文件，62清单项逐SHA一致；9份diff重建精确等于after。history21→23保留全部原记录，15:05旧tick覆盖首次修正、15:06再修的失败历史完整保留。09-25日结原sync与15:19正式只读sync，55个job_id/record_sha逐项一致、policy与原生content_sha也一致。
2. 15:16只读包15文件，13清单项一致。15:15:21写入前备份与15:06修正版逐字同SHA，后续状态保持active_research/per_item规则；history23→24与automation_ticks前缀不变，QUEUE/STATUS仅prepend，日志仅追加。证明原运行内自然文件采用，不能证明另一新cron或原生例程终态。
3. 来源更正包20文件，19清单项一致，6diff精确重建。因子工程在实际群界面否认起草OScore探针，总监已以独立附记更正为总监自产、没有第二角色复核；原报告/探针/错误原稿保留。状态只新增更正条目与history24→25，其他内容未改。

OScore字段盘点的本机原件SHA与云端引用一致，原三表10文件及6字段值/期间核合；但AAPL实际是09-15旧快照/stale，PIT=false，ib使用ni代理，MSFT/JPM未加载。这只是数据需求进展，不能叫OScore复现、全股票池数据到位或alpha。Path A/B探针及完整盘点原件未随包提供，保留未核验。

当前两原生任务的正文和启用由root实际UI核验；完整ID/cron仍只有原更新响应与模型任务列表转述，旧box镜像disabled不代表当前原生任务。Grok15:17曾口头称原生成功，随后明确无法提供原始run导出/截图，已撤回独立完成认证。因此最终准确表述是“新配置保存已核、自然文件采用已核、原生终态未独立核实”。15:24后继tick仅有叙述、无新增原件，不据此追加已验收次数。今日18:15新日结尚未发生，不空等或重跑。

逐项证据见[第一包审查（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[自然采用审查（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)和[署名更正审查（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。

## 修改文件与准确续接

Platform本批10文件：admission_window.py、rank_ic_inference.py两个新增模块；admission_qualification_flow.py、admission_qualifier.py、admission_consumer_checks.py、admission_v2.py、admission_activation.py五处既有接线；三组对应测试。新增producer模块复用原冻结/引擎/门槛，RankIC模块只产研究侧车。HQA修改总监描述、原两routine源稿、TEAM与旧补充稿的现行边界，以及当前计划/导航/PROGRESS/BLOCKED/本收据；原提示词既有WIP保留，不覆盖他人改动。

剩余项不作完成：新窗口正式资金stage/activation的冻结范围接线、真正合格的旧Grok替换、联合cluster/发行人/行业统计、OSAP同证券未来与退市收益/PIT映射、正式新任务自然资格、真实成交及原生终态证据。RankIC和自动新窗已完成部分不要重做；下一会话从[PROGRESS](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/handoffs/2026-09-23-research-continuation/PROGRESS.md)与[BLOCKED](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/handoffs/2026-09-23-research-continuation/BLOCKED.md)续接，不重投旧失败或重跑500来凑数量。

归档说明：原先红失败日志auto-window-red.log含pytest输出的行尾空格，整批git diff --check对此返回2；原字节为证据而保留。源码Ruff、源码及手写文档定向diff检查通过，没有清洗原失败日志来消除提示。原两routine源稿已有WIP继续保留在工作区；云端使用已完整回读的当前源稿，本批未把这两份既有未提交内容混入文档提交。
