# 2026-10-03：当前试验族、新资金消费者与事实证据

**状态：PARTIAL；Platform最终源码 `ef022b724b25dabf6719b5dccc7da9c802bbc488` 的全量v6已通过，native v4已完成parallel→隔离stage激活→authoritative后继作业；10-04 01:39 +08已完成本地发布。** 本次两job、四份准入均完整recorded T0，review/data/consumer资格均passed，实际新增候选、仓与配资为0。独立原件复核已通过，四次完整归档可恢复；最终发布状态统一记在本文末尾。正式账最近只读为89项完整本族加1项异族，未通过隔离实验改写。尚未发现可靠alpha，也不据此宣告Phase2–5全部完成；工程链通过与市场策略通过分开。

本文按主人修正后的任务书及[现行计划 §14](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/plans/2026-09-14-alpha-research-reset.md#14-2026-10-03-修正任务书执行合同现行补充)记账。母验收合同在新结果之前冻结，SHA256 `8c4548410fcd9011aac7557247f4b2911513c0013698f0c3352c86510ecaf207`，见[验收原件（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。DSR 0.95、相关 0.7、基础佣金 1bp+滑点 5bp 不变；不补造历史、不重投旧失败、不手工模拟周期。

## 交付层级和实际边界

| 层级 | 当前可确认内容 | 尚未成立的边界 |
|---|---|---|
| 源码 | 族作用域、D34/registered及旧合同原件适配、共同最低质量、账户来源持仓证明、Qlib换手率绑定、并列成本重放、年度 SEC 查询、先存事实后解释、页面状态与数据截止标签 | Platform冻结 `ef022b72`；HQA产品源码仍为`d3c15925`，本轮文档/证据由本收据所属本地提交绑定；未重启HQA产品服务 |
| 隔离 | 真统计核心、文件/账户消费者、专用 PG 事务、人工正反例、跨作者攻击复验，以及既有原件的独立重算 | 最终ef022全量v6通过；native v4已完成隔离stage及后继authoritative作业，四份T0、0新增配资；独立复核、归档和正式本地发布均另列，见文末 |
| 真实数据 | 正式89项本族完整原件投影、原 DD63 三档费用侧车、原 SEC 六 JSON 年度字段选择；G同一当前窗完成四次有界尝试，第四次完整工程链通过，四份T0；没有可靠alpha | 旧 ETF、30 组合、81 面板没有为凑数重跑；这些原阴性结论不被覆盖 |
| 发布/正式配置 | Platform镜像ef022，backend12293/frontend12357，生产构建与HTTP/数据库/安全状态已验；recipe已原子安装回读 | 正式policy仍parallel、auto_enable=false、SOURCEFalse、无activation；隔离stage不搬入正式。HQA五项既有失败单列 |
| 自然运行 | 原始观察和正式账记录保留；本批只读验证不能制造信号或成交 | 新代码的自然日程采用、完整预测/成熟标签、当前版本独立表现与自动降级尚未验收 |

开工两仓源码/镜像分别为 Platform `a2d52216`、HQA `d3c15925`；原 HQA 两份 routine WIP、交接 WIP及镜像原 CSV 改动均保留。源码、镜像和进程身份各自记录，不能拿主仓 HEAD 当作运行进程已加载的证明。见[开工快照（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。

## 先纠正五项事实与因果

1. 正式 book 顶层没有 `max_hung_correlation` 不代表没算相关。9 个候选顶层均缺该键；5 份与候选摘要匹配的验证原件都有非空值，Grok 为 **0.46755407497861723**。本批修的是“已有同行但不可测时可能放行”等真实缺口，不把历史改述为“全局从未计算”。[只读接线与原件核对（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)
2. 两个旧仓分别记录：`private-identifier-001` 是旧 N=1 仓，初始 [私有金额省略]，已保存现金约 [私有金额省略]，**4 次已提交执行、7 笔成交**；`private-identifier-017` 才是 Grok 仓，启用记录 N=18、现金 [私有金额省略]、0 成交。小族新规则不会撤销旧仓原资金与成交。[开工策略仓原件（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)
3. 成本压力写入独立 `gates.cost`，不回写原增量使用的两侧 `platform_metrics`。只修线性成本门不会改变那批冻结输入的增量判定，**不能承诺挽救 48 个失败结果**。
4. 改分族规则改变代码身份和判定，不自动改变台账字节；真实追加试验才改变台账。历史快照负责重现旧判断，新资金仍须核当前适用族、同行、资格和源码。
5. 工程交付、统计等级、资金资格、实际分配、成交分开验收。没有新增正式资金既不证明工程无效，也不允许为显示成功而强行配资。55 个作业和110份验证不等于55个独立且已被证伪的投资想法。

## 试验族与原件：89 项完整 + 1 项异族

“宇宙、收益定义、基准、频率、费用和市场数据合同”决定可比较范围；`kind`选择原件适配器，不再机械排除真实参与选择的 D34/Qlib；研究方向用于假设、预算和跨族选优追踪，改名不能清零试验。窗口与数据版本继续参与身份，不按每个日期建立空族，也不只按 definition 合并不同选窗。

在本批 `13ae1894` 只读截点，正式90条账的实际投影如下；后续隔离尝试另有自己的追加试验账，不混入正式计数：

| 分类 | 条数 | 含义 |
|---|---:|---|
| 同24股、兼容主动收益合同，原件可重算 | 89 | 当前本族全部成员可核，`evidence_state=complete` |
| 当前本族缺证据排除 | 0 | 15项旧合同已恢复，不再列为外部数据缺口 |
| 不同旧四标的宇宙 | 1 | `universe_mismatch`，单独审计，不进入24股族缺失分母 |

早期 **74成员+15排除、缺失率16.85%** 的红证据保留原样。随后逐项核查证实15项均可由现存原件恢复，实际缺口是兼容适配接线：3项旧definition沿原字典和摘要核验，不补今天默认字段；12项study由原run-id绑定的profile、价格和曲线证明费用及数据合同，并从原回报/期末NAV还原评价本金，逐笔核现金、持仓、滑点、佣金及SPY净买入持有基准。没有重跑旧研究、补写旧账或追认执行资格。见[15项逐条原件矩阵（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)和[保留的早期红证据（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。

独立复核再发现NaN经过最大误差汇总可能漏检，已对实际使用的价格和计算值逐项检查finite/正数；NaN/Inf的持仓收盘价、基准价会拒绝，清仓后不再使用的无关缺价仍可接受。新增7例修前6红/1绿，修后相关 **67通过、0跳过**，未放宽事前`1e-7美元、rtol=0`容差。[反向验证原件（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[修后结果（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

正式ledger、book、policy与验证原件前后摘要均未变化，ledger仍为`8f83cb1f6ea1c3aa4e352811887937b03b9291a3747269b9f9d3ce86d82f895b`。最终注册因子普查complete=true、gaps=0、new_trials=0、writes=0，两条实际同行都保留。该正式只读截点的旧候选资格阻断已变为 **`current_candidate_implementation_changed`**，不能沿用“族缺证据”旧结论，也不能因族完整就宣告资金资格通过。[最终源码正式投影（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[独立复核（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

后续真实native v2暴露了3项旧study派生本金的另一处接线差异：收益投影已使用ledger反推的本金，legacy proof却保留旧默认100000，造成严格Sharpe校验约`1–2e-17`差异。现同步`legacy_evidence.initial_cash`与已证明的`evaluation_initial_cash`，另存`archived_reader_initial_cash`解释旧默认；不round、不放宽`==`，不改原trial/files。±ULP人工路径先红后绿；同一真实augmented输入复核15/15旧成员与完整verifier均通过，收益、统计和T0等级逐位不变。该修复不把旧失败收据改成通过。[根因及窄修（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[三实案只读复验（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

新增只读 D34 原件适配器，按每项实验自己的 request、batch、observation、收益路径 pin、snapshot 和 Qlib 配置核验。独立复核发现“累计收益相同但收益路径被改写”可骗过初版绑定，已补精确路径摘要；原失败及红绿证据保留。旧N=1记录作为异族历史保留；小族不能据此取得新资金，也不借入选实验的费率给其他历史实验补资格。[D34 证据接线（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[路径绑定修复（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

注册因子入口也已补齐真实评价入账：新作业按同一真实假设记录一次；有可核验的 Platform 主收益时，即使双引擎比较失败也保留该评价。基础设施失败只保存当时原件，不捏造统计样本；机械同输入恢复不重复加账，旧无证明作业只读列缺口，不自动补历史账。新`registered_family_evidence`复用既有试验账与generic curve；公共`population_integrity`只追加完整性核验结果，不伪造ledger行或改纯family统计。[实现、来源身份与实际测试（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

注册统计主对象为由原 NAV/初始现金重建的 Platform净总收益，无虚构基准；原receipt的首日`pct_change().fillna(0)`数组保留作旧book/comparison身份核验，不冒充完整净收益。实际人工引擎用例用原成交、现金与收盘价独立复算，未假定“有费用就一定首日亏损”。新资金还须比较生产时绑定的源码文件与执行配置；历史同行只核旧原件暴露，不要求重新取得新资格，亦不改写旧book。磁盘文件摘要不被称为常驻进程加载证明。

最终两条增强攻击已在与`eb44da8a`产品源码逐字节相同的独立树复验：只重封股票池元数据并改目录，公共完整性仍为 **complete=False、gap=1、out_of_scope=0**；同job/源码而snapshot变化的后续成功，旧失败仍为 **unknown**。原请求、引擎和实际行情标的/日历必须相符，才能用已证明的外族标签排除；恢复则须有同一snapshot、targets、calendar、执行配置和producer证明，缺项不猜相同。完整人工N12可走真实资金消费者且只分配一次，N1、漏账或原件变化仍拒绝；这些均不是正式市场赢家。[跨作者最终复核及边界（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[版本一致与执行原件（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

## 新资金：统一最低质量，保留入口身份和旧资金恢复

`capital_quality`共用既有 DSR、health、grade 数学，不发钱、不制造身份。空族及1–2成员不能取得新资金；3–9成员即使 PSR零基准通过0.99仍最多 T1、没有新 $10,000；足够完整成员和其他条件通过才可能 T2。数学 PSR的零基准能力及历史判断保留。

`capital_evidence`从真实原件重建输入，策略定义使用明确普通主动收益；D34使用其选中 Qlib 实验的净总收益及原始合计6bp费用合同，Platform回放的原收益另用于实际暴露比较。合计6bp与1bp+5bp分解合同保留为不同族，不宣称交易执行等价。缺原件的旧候选不能靠 book 自报值或零基准获得新钱；已配资幂等恢复由实际财务身份单独处理。[共同质量收据（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[原件适配收据（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

相关性要求至少20个有效共同日期、唯一日期、等长有限值；无同行明确“不适用”，任一已有同行无法测量就阻断，即使另一个同行低相关也不能掩盖未知。原5个有摘要候选对两条现有仓曲线形成的9对可测比较，与旧日历对齐 Pearson 数值逐位相同。[反例与等价检查（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

跨作者真消费者复核还发现并修复两条实际资金绕过：

- 只改同行 book 收益为相反数，初版可多分配一笔；修后必须核回同行原验证曲线，原攻击在真实 `hang_candidate` 拒绝，分配事件 **1→1**。
- 把真实已配资同行 book 状态改为 verified，初版会把它隐去；修后报 `peer_book_status_mismatch`，同样 **1→1**。

验证前置与最终资金消费者改用适用物理同行及其原件投影；只对确实不再并存的已停止/无敞口对象排除，候选研究去重不替代资金集中度。[初版攻击和修后同路径复验（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

停止状态和空lots文件本身不能证明已清仓。本批进一步按资金消费者实际选择的账户来源核验`strategy:<sleeve>`持仓：删除或清空lots但账户仍有50股，均拒绝新增分配；账户非零quantity却缺`source_quantity`归属，也不能当作0。后者独立攻击修后为`peer_account_unavailable`、分配事件 **1→1**。真实买入后再卖出、账户来源持仓归零，以及从未交易的纯现金停止仓，两个正向仍可排除，未把旧仓永久否决。[持仓反例与合法清仓（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[来源完整性独立复验（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

健康canonical PostgreSQL路径也实跑了缺失/清空lots两个反例：新建repository和直接查询raw账户均确认原50股；两次真实`hang_candidate`均拒绝，账户/ledger/book/sleeve不变，无file账户回退。专用容器端口62734，**2项通过、0跳过**，仅自身容器和测试sibling库被清理；正式5432与正式库未用于此验证。[PG命令、结果与清理回执（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

独立 PG检查使用自建`postgres:16-alpine`容器、动态localhost端口和逐测试sibling库，未接正式5432或正式库。26项最终通过，其中真实PG验证了提交后响应丢失仍只分配一次，以及锁内族变化零持久化副作用；旧“只有book、没有物理仓”的同行fixture修成真实隔离已配资仓，原相关/替换断言保留。两个容器均已只删除自身实例。[命令、红灯与26项结果（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

物理same-chat wrapper最终回归还发现真实生产接线缺陷：Qlib原报表的换手率未进入worker bound receipt，完整人工族仍被成本门拒绝。现已从原`report.turnover`逐日核finite、非负并累加完整窗口，保存到原metrics、沿原摘要绑定到新收据；缺失/非法保留unknown，合法无交易0不被拒绝，不借Platform换手率给Qlib收益代算。真实离线Qlib的61日人工输入，期间换手率与原6bp成本独立反推误差`3.55e-15`；真实Qlib Account买/持/卖另核单位与子窗。旧收据未重写，也未改候选原收益或门槛。[生产修复及原生证明（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

原物理wrapper测试的67条旧断言全部保留，现73条；指定公式1项加两批各9项明确人工历史原件构成N19，真实质量为T2，只有1个authority job、1个Artifact、1个候选和一次$10,000分配，重放不重复配资。该模块实际PG **2通过、0跳过**，证明034/jobs/registry及跨仓wrapper；账户保持原测试`db_mode=file`，资金事务真实经过file消费者，不能将本用例单称canonical账户配资证明。canonical持仓边界由上面的独立PG用例另证。

## 成本与统计：有真实重放，不夸大它能修复的研究结果

并列成本模块对固定信号和同一价格输入，在1x/2x/3x各自重新生成订单、成交、现金、持仓和净值；支持无交易时相同净值，区别`None`保持与空目标平仓。独立复核补上冻结definition与整股、最小订单和执行配置的严格绑定，旧失败反例保留。

本批唯一 DD63真实输入成本侧车的期末净值分别为 **$32,203.09 / $29,604.06 / $27,215.80**，对应2191交易日。独立按原订单、成交与价格逐行重算，最大市值/净值误差约`7.28e-12美元`；未回写原metrics、`gates.cost`或增量结果。它仍是既有策略的费用敏感性诊断，不能称为新alpha，不能宣称挽救48个增量失败。最低费、容量/冲击、压力档第二引擎及正式费用门切换仍未完成。[原件复核、三档明细及配置缺陷修复（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

F按事前机制完成 **163,500条人工记录、270主组+57独立留出条件格**；不是163,500次市场策略发现。跨作者逐行重算、CP界限独立反解、预声明主集合及30条固定旧seed复现均一致，941份原文件前后字节不变。

| 人工校准结果 | 独立核得数值 | 解释 |
|---|---|---|
| 无优势主验收条件最大观察误放 | 0.2% | 最大单侧95% CP上界 **0.945228%**，低于原5%要求 |
| 预声明强阳性：2016期、iid、21期换仓、IR=2 | 主组及独立留出 **89.2%–92.0%** | 最小单侧95%下界 **86.6414%**，达到原80%要求 |
| 同一长窗/月度条件，IR=0.5 | **0.2%–0.4%** | 中等优势检出很弱，不能隐去 |
| 同条件IR=1 | **7.8%–11.0%** | 同样不能概括成高检出能力 |
| 纯市场暴露诊断 | 主网格0–1.2% eligible | 已知β调整真值近0，接受不等于发现alpha |

57组已存引擎原件、171个费用场景的独立标量核算均在事前`1e-7美元`容差内。本复核没有新增MC样本或引擎重放。F是无现有同行仓、完整人工族和预声明成本机制下的条件校准；其成本补偿是人为构造，不能代替完整资金消费者MC、真实市场、最低费/容量、联合cluster统计或当前窗口500资格。[完整独立复核及透明功效范围（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

随后因共享消费者源码身份变化，F v3按**原合同、原输入、原seed**机械重验，已实际exit 0；其summary仍为163,500条、0失败记录、57组/228次已完成引擎调用。冻结命令绑定的F源码摘要为`a524c69678525834de2fdcffc1375936be5390fdaec01a87b9d20e96e8678d90`。这是版本身份重验，不是新抽样研究，不能把v2与v3相加扩大独立N或提高上述弱效应检出结论。v3的941份原文件已由另一作者封存并逐SHA核对；327个JSONL、163500行全部字节与v2相同，57组引擎输入及解压输出也相同。v3封存时29个F闭包文件逐字节匹配eb44da8a；在13ae1894截点又通过公共读取器核对943份引用及当前闭包兼容，文件前后不变、result与前次v3读取逐字段相同。后一次只是读取，新增MC/引擎调用为0，不扩大N；它明确不替代PG或当前真实控制资格。见[封存复核（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)和[13ae截点F读取器（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。[v3冻结命令（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[退出码（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

随后补齐了F证据进入实际stage和warm缓存消费的依赖闭包。已通过强reader的F叶文件现在与control、测试输出及execution envelope一起逐次核SHA；删除、改变或漏报不能因warm命中而绕过。固定`calibrate_admission_semantics.py` driver纳入中央源码身份和window producer sources。原冷路径本来会复核F；本次修的是缓存/持锁路径依赖遗漏，没有声称已发生正式资金绕过。新增依赖反例在a697旧源码14红/1健康样例通过，修后与原stage测试 **29通过**；连同本金等相关集成 **221通过**，两组有重叠。F原有记录没有重新抽样，仍不能与机械重验结果合并N。[发现边界（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[修后真实闭包测试（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[221项（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

## 公开数据、标签与自然事实

SEC年度小片复用原两公司、八个严格tag和六个官方JSON，2959条规范化观察没有被改写。年度期末按原10-K与实际期间锚定，fy/fp/frame不替代财年证明；24小时披露延迟、450天年龄、52/53周和闰年日数均按事前本地工程合同执行，不称SEC投资规则。没有新增下载、财务比率、历史证券映射或OSAP原法结果。

独立反例发现较新原10-K受理时刻未知时仍退取旧年度；修复后该年度保持unknown。明确未来filed记录不会污染过去，同期间未来未知时刻修订只在查询副本排除，不改原snapshot，也不把filed猜成accepted。修复经过另一作者复核，60项通过；原6份真实年度view全部字段与修前一致。[修复及真实影响（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[第二作者复核（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

Qlib的旧`selection_end`仅是原请求数据截止，不能证明公式当时已冻结或未见后面的历史。本批将所有scope、分区和prediction行改为`post_selection_reanalysis`；模型滚动测试保持不变。页面兼容旧`forward_oos`，但明确它只是截止日后复核；原文件不迁写，分区独立组合净收益仍显示未计算。Docker内真实Qlib先红1项，后11项全部通过；宿主未安装Qlib造成的skip单列，不算通过。[标签、调用方及API复核（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

Phase5复用原17:20入口，先保存不可变事实包和相关纸面原件，再调用可选AI解释。独立复核补齐了版本替换journal/旧新定义配置遗漏，并修复相同事实并发创建误报冲突；原探针由6并发1成功变成6成功、仍只有1包。崩溃、篡改和历史GET反例与107项相关检查通过。四个API状态字段不会被响应模型吞掉。[事实归档复核（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

实际隔离只读页面使用已有真实结果，明确展示“旧版本”“截止后不证明未见样本”；模拟复盘显示4个真实成交日、32个估值日、AI失败但事实保留，并诚实标注旧事实尚未单独封存。没有为截图把历史改成新归档。[页面入口及截图/DOM（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

## 正式资格、全量检查和发布仍须分开

正式旧候选在13ae只读截点仍因实现版本变化被拒，该次前置没有运行控制/PG；这与后续使用新定义、新源码及同一经济提案的隔离G重验分开记录，不能把早期“未运行”沿用到后续已执行结果。旧39成员仅作历史引擎来源说明，当前族、两个实际同行、500完整门与资格分别验证。[正式只读截点（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

G仍复用一次真实Futu采集：25标的×2955日，共73875行，75次实际RPC；评价窗2200日、结束于2026-10-02。已执行的三次native尝试没有换价格、窗口、seed或提案经济参数，也没有重新请求provider。[采集收据（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

前三次native尝试必须保留不同原因：

| 尝试 | 实际执行与结果 | 阻断与处理 |
|---|---|---|
| v1 / `13ae1894` | 1个parallel job、2验证；真实生成500控制并做引擎复核、PG458通过 | `control_full_family_unavailable`；旧历史快照按curve单值取别名漏掉不同definition原件，39成员只解析37。已修快照选择和当前stage人口合同，原失败不删除，不能称该次500完整门通过 |
| v2 / `a697a42d` | 1个parallel job、2验证，qualification_flow已注册 | `admission_v2_recomputation_failed`；上述3个legacy本金proof尾差导致真实gate verifier失败。只修派生basis，经济结果及T0未改 |
| v3 / `9218e7b9` | 1个parallel job、2验证；两份review/data/consumer资格均passed，admission完整recorded T0，0新增候选/仓/配资 | 实际stage为blocked，外层`isolated_stage_not_activated`，具体缺`window_id`；未激活stage、未运行authoritative后继job |

第三次baseline未通过DSR；augmented还未通过增量限制、集中度及健康项。这是实际研究阴性结果，不能把“资格程序passed”解释为策略通过。前三次原件与累计预算见[G续接记录（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[v2退出原件（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[v3退出原件（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。

缺失window_id现从**已校验spec → control summary → consumer → stage**明确传递，未知/不匹配继续拒绝，相关 **125项通过**。为避免再靠单点猜测，在v3保存实件上逐字段核整个接口：4507份control原件SHA通过，完整stage预演检查5879个叶文件（其中一个登记分支5876），其余合同通过。预演没有改旧registration/receipt、没有新engine/PG/job，不是新资格或stage激活。[接口矩阵（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[125项（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

native v4在最终`ef022b72`上已实际 **exit0/completed**，完成parallel→隔离stage activated→authoritative后继处理。本次2job、4份准入全部recorded T0，12个review/data/consumer状态全部passed；实际新增候选、模拟仓、配资均0。parallel job保留`failed`研究终态，后继authoritative job为`completed`，不是把阴性策略改成赢家。后继job未再次增加同输入试验账，两个job的价格DataFrame均与原capture精确相等。前三次已用3job，本次2job，累计 **5/5**；没有新provider请求或手工模拟周期。[v4冻结合同（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[退出收据（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[绑定原件的小型摘要（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

隔离stage只覆盖已验证的固定24股、SPY、月度Top5、2018-01-02至2026-10-02窗口；`future_inputs_qualified=false`、`historical_pit_verified=false`。源码常量未打开，正式stage未安装、正式policy仍parallel/auto_enable=false；没有以私有owner的激活替代正式采用。该摘要由原件提取并核引用SHA，独立复核由另一作者另行出具，归档由独立任务进行。

Platform各轮全量保留各自源码和结果，不将后续恢复写回旧日志：

- v2 / eb44：**5830通过、1失败、15跳过、8预期失败，exit1**；唯一物理wrapper缺原件及Qlib换手率接线已修。[日志（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)
- v3 / 13ae：**5869通过、15跳过、8预期失败，exit0**，额外PG2通过、容器清理0。[实际执行（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)
- v4 / a697：**172失败、21错误，exit1**。23:42 +08 Docker engine/VM停启发生于测试期间，170失败+21错误直接为专用PG端口拒绝连接，额外PG2同样失败。另2个behavior当时原因未充分展开，环境恢复后按原样例重跑2通过；不能把旧v4日志改成绿，也不凭日志归因重启发起者。[环境原件（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[恢复后两项（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)
- v5 / 9218：**5902通过、15跳过、8预期失败，exit0**；额外canonical PG **2通过**，仅专用容器清理、exit0。[日志（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[完整执行及清理（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)
- v6 / ef022：**5915通过、15跳过、8预期失败、6 warnings，0失败/0错误，exit0，1258.16秒**；额外canonical PG **2通过/exit0**，专用容器清理exit0。使用localhost:59171，未使用正式数据库。该次结果直接绑定最终源码。[完整日志（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[JUnit（local artifact not published）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[执行与清理（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

HQA实际全量为 **1978项：1956通过、5失败、17跳过、0错误**。在精确开工版本`d3c15925`的独立worktree、同venv中只跑五项：umask077精确复现五红，022对照五过。前三项fixture未固定真实初始权限；后两项是既有恢复器在077下把归档0755文件恢复成0700的缺陷，字节相同但权限不相同。022只用于定位，不能把原全量包装成全绿；全量掩码的具体设置来源未被追踪，不猜原因。本轮不扩大修复无因果关联的恢复工具。按[HQA AGENTS](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/AGENTS.md)、[Platform AGENTS](https://github.com/YIBOWAY/ai-quant-platform/blob/main/AGENTS.md)、现行计划§8及[部署runbook](https://github.com/YIBOWAY/ai-quant-platform/blob/main/docs/runbooks/agent-v0-2-local-stack.md)核对，这五项应作为HQA既有问题单列，不能单独扩张成禁止Platform发布的附加规则；Platform仍须满足自身最终测试、当前资格、独立复核与发布窗口要求。[基线对照、实际收据及准确续接（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

各轮聚焦检查保留执行时身份，**125项窗口接线、221项依赖/本金集成、29项依赖闭包**有重叠，不能相加；对应证据见上文。早期legacy/turnover接线聚焦 **145通过**、旧原件finite反例 **67通过**、Qlib runtime/worker/driver **72通过**；三个集合有重叠，不相加。见[145项（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[67项（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[72项（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。早期检查同样有重叠：共同质量119、原件适配128、费用/SEC/事实归档各自检查、独立PG及替换26、策略桥接整文件31；具体执行版本和原始命令分别见上文收据。测试代码仅为对应合同补足真实人工原件前提，未mock质量/统计/资金核心；原事务故障及拒绝断言保留。[桥接迁移证据（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[人工原件边界（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

## 边界、改动文件和唯一续接点

本批核心文件组：

| 用途 | 主要文件 |
|---|---|
| 同族与D34原件 | [family.py](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/research/gate_v2/family.py)、[旧原件合同适配](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/research/legacy_family_evidence.py)、[D34原件适配](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/research/d34_family_evidence.py)、[研究生产者](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/d34/research_driver.py) |
| 注册评价及漏账核验 | [registered原件/试验/census](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/research/registered_family_evidence.py)、[注册生产入口](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/d34/registered_verification.py)、[原件与恢复反例](https://github.com/YIBOWAY/ai-quant-platform/blob/main/tests/test_registered_family_evidence.py)、[公共资金集成反例](https://github.com/YIBOWAY/ai-quant-platform/blob/main/tests/test_registered_capital_integration.py) |
| 共同质量与财务消费者 | [共同质量](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/research/capital_quality.py)、[原件读取](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/research/capital_evidence.py)、[v2准入](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/research/admission_v2.py)、[资金消费者](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/execution/assistant_remote.py)、[策略库](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/research/strategy_library.py) |
| 当前资格与账户持仓证明 | [资格消费者](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/research/admission_consumer_checks.py)、[资格流程](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/research/admission_qualification_flow.py)、[原件窗口](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/research/admission_window.py)、[激活](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/research/admission_activation.py)、[持仓反例](https://github.com/YIBOWAY/ai-quant-platform/blob/main/tests/test_capital_peer_holdings.py) |
| Qlib原生换手率 | [Qlib runner](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/d34/rdagent_qlib_runtime.py)、[worker绑定](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/d34/worker.py)、[换手率反例](https://github.com/YIBOWAY/ai-quant-platform/blob/main/tests/test_d34_qlib_turnover.py)、[物理wrapper PG](https://github.com/YIBOWAY/ai-quant-platform/blob/main/tests/test_local_research_resource_postgres.py) |
| 成本与F | [成本重放](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/research/cost_replay.py)、[F校准脚本](https://github.com/YIBOWAY/ai-quant-platform/blob/main/scripts/calibrate_admission_semantics.py)及对应测试 |
| 年度公开数据 | [年度SEC查询](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/research/sec_periods.py)、[反例测试](https://github.com/YIBOWAY/ai-quant-platform/blob/main/tests/test_sec_periods.py) |
| 事实和页面 | [事实归档](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/research/paper_fact_archive.py)、[17:20评价](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/research/paper_evaluation.py)、[Qlib分区](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/research/qlib_evaluation.py)、[API响应](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/api/schemas/research_evaluation.py)、[研究页面](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/frontend/components/research/ResearchEvaluationView.tsx) |
| HQA交付 | [计划](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/plans/2026-09-14-alpha-research-reset.md)、[README](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/README.md)、[PROGRESS](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/handoffs/2026-09-23-research-continuation/PROGRESS.md)、[BLOCKED](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/handoffs/2026-09-23-research-continuation/BLOCKED.md)、本收据与[本批证据目录（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)；原提示词WIP保留 |

正式sync只读截点仍55项（54质检拒绝+1历史完成），不等于本批新增55想法；当次 `cloud_acknowledged=false`，不能说本轮已经完成云端全量新采用。无本批新bot、无人工模拟周期、无旧候选批量启用，也没有把未核云端终态写成成功。[2026-10-03 18:32 +08只读sync（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

同批早期[health（local artifact not published）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)确有数据库连接被拒、schema/connector未就绪，现已不能当作当前故障。按既有runbook恢复Docker后，**2026-10-03 17:47 +08**既有容器自动恢复，正式数据库可达、安全检查effective且blockers为空、账户只读返回200；未显式启动单个正式容器，未迁移、改开关或手工paper-cycle。[实际恢复回执（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

**19:45 +08**的正确`/api/health`探针为200/ok，database与Futu OpenD可达，command ledger相关schema及connector就绪；`live_trading_enabled=false`、`release_authorized=false`保持。19:43快照中的`/health`是错误路径的404，不能覆盖随后正确路径的结果。此前emergency提示属于数据库不可用时的保护结果，只读查询未发现用户emergency_stop事件，不据此称用户暂停。[最终健康原件（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[事件只读核对（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

该次恢复的是原部署运行环境，当时本批源码尚未发布。19:43只读快照中Platform镜像仍为`a2d52216`、HQA镜像为`d3c15925`，backend PID3618从镜像目录运行、启动时间为10月1日；该快照不是新`ef022b72`模块已加载的证明。原ledger/book/policy摘要未变，不能把健康恢复、API存活或估值天数当作自然成交成功。[镜像/进程/正式摘要原件（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

随后原部署在 **2026-10-03 22:35 +08** 自然周期实际`status=ok`、`calendar_ran=true`，检查2仓、无sleeve错误；新信号和成交均0。此为旧镜像自然恢复，不能当作本批新源码采用或新策略效果。[自然日志（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

Computer Use在 **2026-10-04 00:31 +08** 的一次尝试 返回`Sky Computer Use native pipe startup failed`，故当前云端状态未核验；cloud_writes=0、未重复创建routine。该事实只描述此次连接失败，不把旧“暂停研究”提示重新应用到云端。[原始错误回执（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

**唯一下一步：从已发布ef022及新recipe核下一次自然任务/原17:20事实归档；浏览器连接恢复后补正式视觉与Grok自然终态。** 不重投旧失败，不用F合成结果替代真实500，不因为没有策略赢家改验收标准。

原计划其余开放项继续按原标准保留：正式配置/资格采用与后续新窗口、自然观察；原OSAP同证券收益/退市/PIT身份；公开SEC历史证券与收益标签/行业；家族C量额和币种合同；联合cluster不确定性；真实最低费/容量/冲击及对冲交易合同；完整预测/成熟标签、当前版本独立NAV、预设降级/恢复规则和自然周期。不能以本批小片关闭整个Phase2、Phase3、Phase4或Phase5。

## 最终整批验收与发布状态（唯一收口位置）

当前最终源码`ef022b724b25dabf6719b5dccc7da9c802bbc488`，代码摘要`736d9cc9bba7ff3d7893ac52e11830da385f4455b16376f3fc50fa02557c6625`。整体PARTIAL，以下区分实际完成与后续待验。

- **最终检查通过。** Platform v6：5915 passed / 15 skipped / 8 xfailed、6 warnings，0失败/错误、exit0，1258.16秒；额外canonical PG2通过，专用容器清理成功。HQA全量仍1956 passed/5既有失败/17 skipped，原件和同源码基线对照保留。[最终测试执行（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)
- **真实隔离资格完成。** Native v4为同原capture/假设/seed，2job/4验证，stage activated→authoritative后继completed；四份recorded T0，实际新增候选/仓/配资0。首次N90凭据在试验追加后过期，stage重新按N91核验。独立作者逐SHA核stage5912/F943/control4507原件、原生PG504通过及正式账户完整前后签名。[独立评审（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[小型摘要（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)
- **原件自包含已交。** 四次资格尝试均保留，28个不超过64MiB分片可还原，最终v4为24225文件且实际逐size/SHA/mode恢复核验；对应精确源码亦封存。冗余整包留本机，索引不冒充它们已入仓。[四次归档索引（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)
- **本地发布完成。** 10-04 01:39 +08，Platform镜像ff到ef022；生产构建成功BUILD_ID `-wNJKf0YErMLd6vD0URk3`，backend PID12293/frontend PID12357在ff后启动，cwd均对应镜像。核真实数据库/必要schema、安全状态、禁止自动迁移和前端HTTP；两个镜像运行CSV摘要保持。只重载这两个服务，未重启Hermes/研究worker/Docker或触发paper周期。[发布脚本评审（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[实际命令与进程收据（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)
- **正式recipe更新完成。** 先原件备份，再worker→queue非阻塞锁、旧SHA CAS及既有原子writer，0600回读一致，SHA `2f9e89417ba13edb19fe0283c59a2c01177fa4ef7c7ba33816847ffa6c9e05eb`。仅更新规则/原件路径，稳定F941原件与943读取已核，不依赖旧worktree。policy保持parallel/auto_enable=false，SOURCEFalse、正式无activation；未复制私有stage/资格到正式。[配方安装（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[稳定原件恢复声明（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)
- **正式账户和接口已只读核。** 发布后canonical全值快照及签名与基线相同、in_sync；正式ledger/book/policy未变。八个真实API/页面HTTP通过；旧N1仍7笔成交、Grok仍execution_ready=false/版本失配/0成交。paper-evaluation实际返回facts_status、interpretation_status、fact_archive_status及archive字段，旧记录如实为legacy_not_separately_archived，AI失败不抹事实。[发布后原件（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)
- **自然与视觉验收未完成。** 旧镜像22:35自然ok但0信号/成交，不计本批自然采用。用户回复恢复连接后Browser仍无实例，Computer Use仍native pipe启动失败，因此正式视觉及云端Grok后续终态待验；源码隔离页面实际截图保留，不能代替正式视觉。[连接实况（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[源码页面证据（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

发布后sync仍55作业（54质检拒绝+1历史完成），但38项旧配对的当前核验投影变partial，content SHA由2c987e11…变38d402c2…。这38项保存的增量判定实际为37 failed加1 passed（三个checks均保留），不能概括成38个增量失败；通过一项增量也不等于通过完整准入。76/76份当前validation核验均报strategy_validation_inputs_or_code_changed，唯一源码漂移是qlib_evaluation.py；76份冻结输出摘要仍匹配，38项增量按原指标重算全等。该校验先于v2资金资格消费。这是当前可用性投影变化，不是历史未计算或原件被改写，亦不证明48个失败被成本修复挽救。[逐字段差异（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[最新只读同步（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[38项只读核验（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

HQA文档/证据以包含本收据的本地提交及`DELIVERY-MANIFEST.json`绑定；原两routine WIP继续未暂存，不推远端。尚无可靠alpha，原OSAP、真实最低费/容量/冲击、联合统计、历史证券/成熟标签及自然采用等维持原验收和PARTIAL。
