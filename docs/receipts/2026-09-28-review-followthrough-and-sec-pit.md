# 09-28 审查续修、SEC 时点数据与成本预检

状态：本批实施、相关验证和Platform发布完成，Phase2/Phase3 整体仍为 PARTIAL；云端状态/队列两包已按原件验收。没有新 alpha 认定、模拟配资或手工交易周期。

起点为 Platform `41071f65`、HQA `82d9cbb`；开工镜像仍为 `368a8ac6` / `d7a7d57`，backend PID87600。用户所述全量回归的 JUnit 已现场读取：Platform 5439 tests、254 skipped、0 failure/error；HQA 1969 tests、17 skipped、0 failure/error。它们是上一批最终字节的记录，不是本次新增源码的全套证明。原两份 routine 源稿 WIP 保留。

## 核验后的修复

1. `activation.json` 断链在上一批仍被当成 absent，隔离假账户确实能走旧启用路径。本次用 `lstat` 识别目录项，非普通文件、断链、读取失败和非对象 JSON 全部拒绝，只有确实缺失才算未安装。读取端与撤销端均先检查类型，不会卡在 FIFO 读取。
2. 撤销与重新审核共用原 `activation-review.lock` 非阻塞串行；相同状态反复撤销分别归档，不覆盖第一次原因和时间。删除前再次比对摘要。显式 owner 撤销后恢复旧规则的原合同未扩大；正式没有执行撤销。
3. MDE 输出改为“使用当前样本标准误的正态近似规划值”，明确不是硬检出阈值、不是已校准的检验功效，也未调整多重比较。标准误的实际来源是 delete-one-block jackknife；原历史回测与区间不改。拒绝的统计重采样计入失败比例，不能把不存在的数值放入方差分母。
4. 家族C上一轮勘误仍把2020小样全窗写成一致，已按原CSV追加更正：AAPL为9/10日一致；早窗93/105日一致，12日差异为−3.98584%至+2.61277%。被拒子进程只能确认发生在OpenD连接前，阶段、模块与目的未知。

本次采用不同作者交叉检查，明确为同模型同行复核，不以代理数量冒充外部独立认证。准入初次修复后的撤销非普通文件遗漏、SEC的时序/坏响应和费用汇总溢出均保留红灯与修正记录。复核范围和精确字节见 [activation（local artifact not published）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md) 与 [stats-cost（local artifact not published）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。

## 数据建设：已取得真实原件，尚未取得策略资格

按计划 §8 A6 实现 `research/sec_pit.py` 与 `scripts/sec_pit_pilot.py`。接线为官方 submissions/companyfacts 原 JSON → 保留版本的财务记录 → 明确 UTC 截点的 as-of 查询；不接资金、不替换 Longbridge 当前公司观察、不把当前 ticker 当历史证券身份。

首轮在请求前固定 AAPL/NVDA 两公司、八个严格 US-GAAP 概念、四请求，4/4 HTTP200，8,205,841 字节，0重试。随后单独冻结原响应列出的两份历史 submissions 文件，2/2 HTTP200、441,564字节；没有重下首轮四端点。原件与捕获源码版本均另存，前后摘要核验一致。用户提供的 SEC 请求身份只存 owner-only 本地配置，不入公开收据。

| 范围 | AAPL | NVDA |
|---|---:|---:|
| 八概念的原始观察条数 |1399|1560|
| 补历史索引前缺受理时间 |569|1078|
| 补历史索引后缺受理时间 |0|0|
| 当前截点可选 concept-period 版本 |575|694|
| 当前截点因最新表单不受支持而阻断的期间 |29|5|

上述条数是财务观察和期间版本，不能当成公司数、独立因子数或交易样本数。保留修订，晚公开的数字不能回填更早截点；未知时间、相同申报冲突、错误单位或最新无效版本明确阻断。严格 `Revenues` 标签在 AAPL 有陈旧值，不自动换成其它收入标签；`fy=2027` 可在2026年合法公开，不能简单按财年数字剔成未来数据。

这是按今天取得的官方历史申报信息重建可得性，仍不是“当年保存的API版本”证明。两公司不构成宽宇宙；OSAP的PERMNO后续/退市收益与历史映射仍缺，完整因子定义和字段映射、日频过期合同、交易与收益输入也未完成。`pit_backtest_ready=false`保留。详细原件与独立算术核对见 [SEC证据（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。

主人本轮明确没有WRDS/CRSP访问权限或已购相关收益数据，选择优先公开数据路线。下一步从已保存SEC原件冻结财务字段、期间与可用期限，再建设历史证券映射和可执行收益输入；原OSAP验收保留外部阻断，不等待主人购买、不冒充已复现。

## 组合费用预检

新增 `portfolio/execution_costs.py`，通过原组合driver的 `--cost-preflight-input` 分支接入：封存组合净目标 → 原 OrderGenerator → 每个净订单的情景费率、最低费和已知成交量预算。费用按净订单收一次；容量基于决策时已知的原始量，不拿次日全天成交量预测开盘成交。缺原始价格、币种、单位、可得时间或来源身份时输出 not_evaluated。

此入口不创建成交、不计算新净值、不修改默认1bp+5bp或资金常量；不把情景假设称为券商实际报价。费用与容量预检也不能代替现金/库存可执行性、整股约束或冲击模型。固定检查原两组合1556笔已保存净订单，缺相应字段仍为not_evaluated，未重跑引擎或生成新收益。T3.4后续完整成本重放、实际组合执行资格与T3.5对冲合同仍未关闭。

## Grok 与页面

09-28 15:29正式只读 sync-report 仍55项（54质量拒绝、1历史完成），content SHA `2c987e113bed5653d225cdb8c4e6f7744b062aeb1acb8f58ff4ee6994644d6a9`。已用 Computer Use 下载09-27自然日结包，176840字节、SHA `69a68a48117523a704a207a4a168d3ec07e2ebe368dc5ff193c32c40418aea32`，其中全部items与本机逐项一致。两原例程启用、原持续研究13段提示词已只读回看。

原总监已回传两份实际文件包，本机按清单逐个核对47+14条。active=true不变，paused_at/pause_reason置null，旧原文进入pause_reason_history；SEC数据任务归属本机Codex，并更新为small_sample_completed_not_unblocked。原方法/数据/工程缺项没有被清空。未新建Bot或例程，未重投旧失败。

正式浏览器路径是“模拟账户 → 展开策略仓”。旧Grok仓仍清楚显示“因版本失配未生成信号、0笔成交、纯现金”，配置列表读取的既有告警仍存在，没有称整站全绿。页面原件见 [页面证据（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。自然日志最新已读记录为09-26 22:35 data_unavailable/0成交；没有补跑周末或缺席周期。

## 最终检查与发布

Platform源/镜像均为 `a2d5221654a04bdc5b16813d6d135459e98aca37`，准入核心为 `8357cf06a72b2e5524ee1126b2fa560cfc67132ff278d51523b5d1a812c88bfd`。后端旧PID87600已退出、新PID95268健康，导入路径位于部署镜像，frontend PID45867未动。本批没有前端源码更改、重建或服务重载。

相关实际检查均exit0，分组有交集、不相加：

| 检查范围 | tests | failure / error / skip |
|---|---:|---|
| 开工fingerprint/definition bridge基线 |50|0 / 0 / 0|
| 准入、窗口、资金消费者、intake定向最终检查 |190|0 / 0 / 0|
| 主动指标、加权IC、组合与成本预检 |99|0 / 0 / 0|
| SEC解析/采集错误合同最终检查 |32|0 / 0 / 0|
| 脚本索引与runtime_status |8|0 / 0 / 0|
| HQA预算事件digest_scope |23|0 / 0 / 0|

Ruff与diff检查通过。新错误反例均保留先红记录。SEC捕获后仅修复坏JSON回执及driver说明，捕获版源码单独存证；最终说明与审核版本的纯docstring差异已由主Agent逐摘要复原核对，未重发请求。精确命令/JUnit/源码与审查摘要在 [release-review.json（local artifact not published）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。

发布脚本第一次因调用方传了短SHA而在更新镜像前拒绝；改用已核完整SHA后执行成功，失败前置记录保留，未放松检查。[发布收据（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)核明policy、recipe、trials、book与两个既有镜像CSV逐字节不变。新核心**没有重做或取得500/PG完整研究资格**，没有把旧d182资格贴给8357，正式activation仍不存在。

15:54:46只读核对：正式policy/items/content摘要、全部策略仓记录与发布前相同；旧Grok仓cash[私有金额省略]、lots0、executions0、`execution_ready=false`，仍因版本失配阻断。浏览器发布后在真实导航下再次核到相同状态并截图，不以健康检查证明自然执行成功。

原Grok总监在15:57回传主包634811字节（SHA aed2ee9b…）及补充包431110字节（SHA 9dd0679f…），61清单条目全部匹配；补充包15:56:43状态及其before副本均保留active=true和清理后的当前暂停字段。SEC状态更新也与本机实际结果一致。此前界面连接中未被当作停工证明。退市收益单独数据需求已交原任务续接，不为此新建策略或等待逐项批准。后续自然日结/新资格/成交仍各自验收。原件与复核程序见cloud/owner-sync-package-check.json。

剩余事项持续登记到现行 [BLOCKED](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/handoffs/2026-09-23-research-continuation/BLOCKED.md)，不因研究数据小样成功关闭Phase2或Phase3。

### HQA发布补记

16:11 HQA源码与镜像已同步到 `2a1b9d48a523b364d7c5e76273da43efe17dbaf7`。这包含前批预算事件的digest_scope更正及本批文档/证据；该预算模块仅被一次性CLI调用，无需重载Hermes常驻服务。Platform仍a2d52216/backend95268。没有推远端或运行任何业务作业。后续仅证据/收据补记提交时，不改变这两个产品实现身份。

本轮全部新SEC原JSON与原件、两批捕获源码、云端两包和真实测试日志均已入HQA提交。原始pytest失败日志/UI文本含尾随空格，全目录diff whitespace检查如实为exit2；作者文档/Python检查为exit0。原始证据未为消除排版告警而改写，这不属于测试失败或放宽断言。

### Grok提出的时区疑点与公开路线续接

Grok随后主动核对本机SEC样例，提出财年/实际期间、累计与单季、修订及时间戳需要明确的事项。前两项已由本机按start/end而非fy/fp选择事实的合同保留，完整因子语义仍未定义；多版本原值也没有被覆盖。其新字段规格/退市收益需求包尚待原任务后续回传，不据“已写好”提前验收。

时区疑点另以事前固定两页官方filing index核验，2/2 HTTP200，未重下六份JSON：AAPL 2018-11-05 Accepted 08:01:40按纽约冬令换算为13:01:40Z；NVDA 2026-08-26 Accepted 16:36:00按纽约夏令换算为20:36:00Z，两点与原JSON差0秒。保留提供者Z解析、源码不改。本结论是两个样本的局部一致性；页面Accepted本身不带offset，没有声称全历史时区或实际公开传播延迟已认证，PIT仍False。见[官方原件与核验（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。

公开数据优先选择已同步原总监并获接收回复。下一准确续接点是SEC事实语义/期间/过期及历史证券映射，保留OSAP授权数据缺口；费用完整重放需真实raw量额与执行合同。原任务和例程延续，不为研究空结果开新Bot或重复失败提案。
