# 2026-10-04 E2E修复、卖权筛选与本地发布

**本批已修复上轮9类问题，并完成本地发布与相关页面复验。卖权推荐的空白读取问题也已修复，原有20条记录恢复可见。** 没有把研究准入、独立留出或完整期权交易策略的剩余工作标为完成。

最终 Platform 源码与部署镜像均为 `67b526e16ca418ec012ad4029a00fed413c794a9`。核心修复提交 `e6245824`，后续 `2d528c74` 修正“未入选”计数文案，`67b526e1` 清除历史聊天页脚对不支持分支的承诺。正式前端 BUILD_ID 为 `o7SJrGCyCkRP8TfhbwUm3`，PID29191；后端PID23408运行本批核心修复，后两次仅文字改动，Python源码逐字未变，未重复重启后端。

## 修复与验收

| 问题 | 处理 | 验证依据 |
|---|---|---|
| 新对话快速发送写入旧会话 | 深链不再反向覆盖刚创建的会话；导航及写入资格核验结束前锁定发送 | 隔离Chromium人为延迟路由仍正确绑定；正式快速新建/发送后，旧`web_760866…`只有OLD标记，新`web_044d9a…`只有NEW标记，原生API逐项核对 |
| 一条旧配置让整个列表500 | 只读目录逐项展示历史失配与缺坏原件；创建配置名称检查使用同一只读目录；旧版本不进入开仓选择，执行读取仍严格 | 后端反例、隔离坏原件、正式GET200及浏览器旧59a提示；原件未改 |
| 最低年化15%没有真正过滤 | 最低APR、IV、权利金等选定条件实际参与筛选；候选与仅观察项分开 | 同一1042条SPY输入逐项对照；正式SPY0条/NVDA4条均按15%条件显示 |
| 切换详情残留上一策略来源 | 来源节点使用独立key，详情随条目身份重建 | 自动浏览器及正式Browser Use：切到动量后旧模板来源0条、MomentumFactor 1条 |
| 风险失败原件被前端拒收 | 合法失败原件保留可读，仍标失败；错身份、损坏和超大载荷继续拒绝 | 正式页面可读原`paper_account_snapshot_http_503`，不再只报`results_response_invalid` |
| 保存策略详情恢复成当前默认参数 | 从完整保存请求恢复；显式null不混默认；缺字段或策略元数据时只读；按runId重建 | 原参数/缺字段/缺策略反例及隔离保存sample原件Browser Use；正式未造样例研究来凑证据 |
| 不支持历史精确分支仍可确认 | 官方模式从后端明确不可分支，详情和页脚均不再承诺该能力；仍可读历史、新建空白会话 | 原生后端两来源反例与正式页面`native_exact_fork_unavailable`说明 |
| 账户到地图偶发不跳 | 此局部视图切换改用原生链接，不依赖客户端路由 | 隔离3次、正式2次均Document GET200；唯一底层Next导航原因仍未证明，记录为兼容修复 |
| 逆序日期误报数据源不可用 | 表单先指出日期错误，后端在数据访问与入队前返回422 | 正式浏览器0个POST；隔离绕过UI仍422，同步与异步都覆盖 |

完整证据入口为 [`evidence/e2e-repair-options-20261004/`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/evidence/e2e-repair-options-20261004/README.md)。正式聊天隔离、配置/地图/日期及来源切换均使用 Browser Skill；Grok使用Computer Use。源码审查与静态测试没有代替正式页面采用证据。

## 卖权为什么经常没有结果

### 1. 推荐原件存在，却因两个Python版本的微小算分差异被拒读

扫描工具使用Python3.12.13，正式API使用Python3.11.15。两个版本的普通浮点求和结果在7条记录上相差约`1e-14`，旧读取器要求评分完全相等，导致20条候选所在的整份快照不可用。

本批使用`math.fsum`使评分跨版本稳定，回读只容忍极小舍入差；`1e-7`分数改动、NaN和权重键变化仍被拒绝。两个实际解释器复算由7/0条不一致变为0/0。**没有修改旧generation、meta或IV历史。** 正式页面现在显示10-02快照20条、11标的、33/34覆盖，原XLY失败仍保留；CSV实际下载20行且校验过内容。

### 2. 收益目标确实高于部分标的当前可提供的权利金

SPY、平衡条件、DTE10–21、最低中间价毛权利金年化15%的冻结输入：

| 分类 | 修复前 | 修复后 |
|---|---:|---:|
| 错列为合格且低于15%的合约 | 50 | 0 |
| 基础质量未过 | 原字段不能表达完整互斥分类 | 980 |
| 基础质量过、个人条件或市场状态不符 | 同上 | 62 |
| 全部符合 | 原50条均不满足收益门槛 | 0 |
| 单独展示的观察项 | 未单列 | 最多10条，不计入合格 |

三类结果合计1042，所有基础质量拒绝原因逐条未变。只差收益要求的合约中最高中间价权利金年化11.83%，低于当前15%要求。正式页面也复现这一结果。使用同样15%和质量检查查询NVDA，得到4条合格候选；这是不同标的的实时只读查询，不是随机A/B测试或收益验证。

筛选页现明确说明缺数据、报价、流动性、事件、个人条件分别造成的排除原因。默认15%不变，系统不会自动调低条件；观察项不能混入候选。Panic状态也不会被误导成“只需降低APR”。

### 3. 把权利金数字与真正的策略收益分开

新增买一价权利金估计、每张开平仓费用估计、扣该费用后的买一价权利金年化和报价时间。费用留空保持未知。中间价、买一价和物理EV都有各自含义；这些数值没有覆盖买回成本、期权负债、指派和持股盈亏。

本轮正式NVDA详情以**测试输入每张2美元开平仓费用**验证：中间价权利金年化28.82%、买一价28.42%、扣该费用后28.19%。2美元只是验收输入，不是用户券商的实际收费，也不是推荐交易。

美国个股期权可能在到期前被指派，现金担保卖Put需具备按行权价接股的现金，备兑Call需对应持股。依据：[OIC指派说明](https://www.optionseducation.org/referencelibrary/faq/options-assignment)、[OIC现金担保Put](https://www.optionseducation.org/strategies/all-strategies/cash-secured-put)。Cboe的策略指数方法也区分报价、交易价格和成本，不能把一个中间价年化数直接当成真实策略回报。[Cboe PutWrite方法](https://cdn.cboe.com/api/global/us_indices/governance/Cboe_PutWrite_Indices_Methodology.pdf)

完整期权策略回测仍需要历史合约链、可成交报价、买回/费用、期权负债、持股与现金账、到期及提前指派。本轮没有新增期权自动交易或完整收益账本。

## 第三方意见的当前适用性

- **不需要切回coo-unify。** 正式8765/3001均来自本地镜像，旧8876/3002没有监听；实际PostgreSQL为`quantplatform`，安装的聊天/intake入口也指向镜像。图上分叉不是混用代码或数据库的证据。
- 旧mandate缺失只登记路径仍能在历史分支找到，但现役同聊会对缺材料返回`needs_input`，齐备后真实enqueue；Grok走专用intake。没有为了旧审计重开已退役入口。
- 当前已有504/126/126日滚动训练、验证、测试及2日隔离；完整独立未见留出仍未证明。双引擎一致性有价值，但不能替代alpha或新资金资格。原计划的真实质量要求保持。
- **IV按扫描次数累加是旧判断。** 当前已按ticker、ATM30 measure和交易session去重，再取最近252个session；不足30日仍展示积累中。没有重复修或删旧历史。
- 旧Hermes options cron自09-21以`migrated_to_platform_launchd`暂停；现役business LaunchAgent已接管。10-01/02/03 22:00自然执行均ok，原20条generation正是自然扫描产物。旧cron保持关闭，避免双调度。

逐条源码、运行身份和只读数据库证据见[第三方审计复核](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/evidence/e2e-repair-options-20261004/runtime/THIRD_PARTY_REVIEW.md)。

## Grok同步已闭环的范围

08:30通过Computer Use向HQA-研究总监发送了主人已确认的最小回执，限定只读、不新增研究/不改策略/不配资/不手工周期。Grok返回Path ZR及08:32的新原件；已下载新的sync-report、capabilities和compare附件。

附件SHA与回传值一致；本机独立比较55条**完整item**、job/record摘要、policy和content摘要，无差异。01:19 UTC发布后本机再次只读导出的摘要仍是`38d402c2…`，55条仍54拒绝、1完成。旧日结LAST_KNOWN指针没有被冒充成本次LIVE；本次回传原件另存。[完整对账收据](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/evidence/e2e-repair-options-20261004/grok/verified-reconciliation.json)

这证明研究结果对账一致，不表示Grok已经检验本批所有新UI功能或发现新alpha。后续尝试恢复原生窗口时出现`cgWindowNotFound`，没有借此伪造新的云端版本采用确认。

## 测试、发布和数据影响

| 检查 | 实际结果 |
|---|---|
| 前端全量 | 141文件、889项通过 |
| 本批前端聚焦 | 357项通过；后续文案相关13项、318项通过，与全量重叠 |
| Hermes API/分支 | 35项通过；隔离Chromium生命周期和会话竞态4项通过 |
| paper/config/日期 | 受影响5文件122项通过；最终catalog+paper API53项通过，组内重叠 |
| options | 263项通过，随后Panic单项通过；独立审查101项及1042条全量不变量检查通过，不能相加 |
| 来源切换 | 独立Chromium1项和正式Browser Use通过 |
| 类型/构建/静态检查 | tsc、源码构建、每次正式镜像构建通过；修改产品Python/前端静态检查通过。原backtest测试文件23条E501已与HEAD核对，不包装成全仓无警告 |
| 独立审查 | 核心42文件/24产品文件摘要审查通过，root参数修复的两项复审发现已修复关闭；两次文字补丁另审 |

本轮没有因HQA文档改动重跑HQA全套，也没有声称重新通过Platform全部后端测试。测试按实际影响链选择，完整红绿原件和各组范围均保留。

首次核心发布成功。第一次文字补发布时，Next构建已成功，前端`bootstrap`首次返回EIO，短时无3001监听；同命令重试成功恢复，原失败收据保留。最后页脚文字采用现有LaunchAgent的`kickstart -k`重载前端，最终HTTP/BUILD_ID/版本均核验；没有重启Hermes或运行paper日程。

正式账户完整签名发布前后均为`2293d66a…`，完整快照相等、`in_sync`。trial仍91，book/policy/recipe与上轮审计全部哈希一致；没有新增研究、配资、模拟周期或成交。镜像两份运行CSV与主人两份Grok提示词WIP保持。没有远端推送或正式迁移。

准确发布记录见[核心发布](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/evidence/e2e-repair-options-20261004/deployment/release-result.json)、[文字补发布恢复](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/evidence/e2e-repair-options-20261004/deployment/copy-followup/recovery-result.json)、[最终前端](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/evidence/e2e-repair-options-20261004/deployment/footer-followup/release-result.json)、[正式账户对比](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/evidence/e2e-repair-options-20261004/deployment/account-comparison.json)。
