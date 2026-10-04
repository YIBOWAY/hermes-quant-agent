# Grok Bot 投研团队与本地自动研究接入收据

2026-09-09 17:41 +08 复核：七个 Bot、六成员工作群与总监每日 18:15 例行任务已配置，
首批由 Grok 发现、整理、提交的真实研究已完成本地两组验证，并为增强版自动分配
[私有金额省略] 模拟资金。Grok 已查询实际终态并回传群消息。新模拟仓尚无自然观察成交；
每日例行任务已启用，但本次收尾时尚未到首个定时时刻。

## 授权与实现范围

用户本次明确要求正式接入、七角色配置、取消重复人工研究确认、自动回测与多因子验证。
专用 intake 持续授权覆盖新提案、固定基线和增强组合验证，以及自动质检通过的新模拟版本。
无需逐条确认、人工提交代码或手点 digest；机器仍校验 digest。DSR 0.95、相关性 0.7、
1bp+5bp 和两倍成本检查未放宽。旧候选未批量启用，没有实盘操作或手工模拟周期。

HQA 起点 `0d87066f7d470e84f4f79df5deb0c6b636c0f569`，Platform 起点
`df003eb510f8d772f468f90005b8c04c752d4ac7`。两仓既有 WIP 保留；本地提交后只对
部署镜像 fetch/ff，无 GitHub push。原 D-21 gate/holdout/trials 文件未删除：其中有既有
WIP 与测试/恢复引用，新 intake 不依赖它们完成人工晋级。

## Grok Bot 实际配置

- App 0.44.0；七位为 HQA-研究总监、HQA-市场观察、HQA-论文机构、HQA-开源社区、
  HQA-因子工程、HQA-多因子研究、HQA-独立质检。原 `grok` Bot 保留。
- “Hermes 日线投研”包含前六个 Bot；独立质检经总监私聊交接，首批七角色均实际参与。
- 唯一 routine 为总监的“每日因子发现与本地验证”，每天 **18:15 Asia/Shanghai**，
  界面开关已开启；其余六位没有独立定时任务。当天复用已完成首批，之后按实际日期新建批次。
- 本机执行为“始终允许”，自动审核保持开启。专用研究资料与 intake 的
  capabilities/submit/list/show 自动允许；其他本机修改仍保留询问。
- 首次 capabilities 曾被自动审核拦截，后成功取得。规则澄清后，修正格式的 submit 与 show
  均直接完成；Bot 17:33:37 明确回报没有人工批准卡或自动审核拦截，实际本地收据证实投递。
- X 插件已连接；24/32 个读取工具启用，8 个创建/删除/更新操作关闭。未安装原交易插件。

七角色仅借鉴 [HyperGrok v1.4.3 固定版本](https://github.com/galleonlabs/hypergrok-trading-desk/tree/15733578b5358ab838f9d9f245af1c4e03ef3b2a)
的分工与交接，中文职责重写，未运行第三方 bootstrap。配置正文与来源目录在
[团队配置包](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/output/grok-bot-team/TEAM.md)。云端已保存的目录为
`/workspace/hqa-research/team/config.md` 和 `/workspace/hqa-research/sources/catalog.md`。

## 本地接收与部署

- 产品锚点：HQA `5791540`，Platform `219b8f81b317d767d53ab5df4c9f2461840738f9`；
  包含 intake 主实现、模拟日程修复、能力语义补充和安全的字段错误回报。后续 HQA 提交只整理本收据与配置。
- 正常 stack restart 完成生产构建与四服务 readiness；未调用 paper-cycle。
- `~/.hermes/scripts/hqa-research-intake.sh` 与专用 Skill 已安装，权限分别 0700/0600。
  `com.aiquant.external-research-worker` 每 300 秒消费至多一个持久任务；RunAtLoad=false。
- 正式 policy 为 enabled=true、auto_enable=true、每日最多 3 份；Grok 流程另限每日最多
  1 份。当前固定 24 股、SPY、Futu QFQ 日线、月度 Top5 做多、rank 等权，最多 3 因子。
  不做任意组合枚举；有基线时只运行基线与增强两组。
- 新定义调度已接上既有日历。预估订单为空时仍可在需要调仓日安排真实开盘重算；不调仓或
  无有效信号不创建执行。启用本身不立即成交。
- intake 原子绑定新定义的 origin/job/digest；只允许本 intake 真正创建的新增强版自动启用。
  重复/旧定义不会被冒领；超时先查状态，未知副作用不盲目重试。

## 首批真实过程与身份

批次与 proposal：`HQA-20260909-01`。Grok 从 George–Hwang 公开稿与 JKP 实现提出
near_high_252，表达式 `$close/Max($close,252)`，本地规范 ID `formula_fcc06e9c023c8e3f`。
来源为 [作者公开稿](https://www.bauer.uh.edu/tgeorge/papers/gh4-paper.pdf) 和
[JKP 实现](https://github.com/bkelly-lab/jkp-data/blob/main/src/jkp/data/aux_functions.py)。
原论文组合、JKP PRC_ADJ 最少 120/252 观察和本地完整 252 日 Futu 收盘口径的差异已明确写入改编说明。

17:21 首次 JSON 因 published_at 只有年月、retrieved_at 缺时间与时区被拒，**零入队**。
本地补充安全的字段路径错误和 schema 描述后，Grok 自行修正同一提案并重交，没有另造研究。

| 事实 | 收据 |
| --- | --- |
| 本地任务 | `intake-d39bb34ddb719b7913834176` |
| 接收 / 定时 worker 开始 / 完成 | 17:29:44 / 17:29:50 / 17:30:14 +08 |
| payload SHA256 | `f934a7982ec979f1dfce702b99cc6c9c107f30dbb037359508c1e4834309471f` |
| 基线定义 / 验证 | `strategy-3b9de0d52f94114101ab5748` / `validation-2f29719548df4f088fa247d77f7bcc6c` |
| 增强定义 / 验证 | `strategy-a75edc7e728285bd32b8b299` / `validation-81ba10535cd74642b3ae9b84967709e5` |
| 新模拟仓 | `private-identifier-017`，[私有金额省略]，`paper_running` |
| 最终规模 | 1 个 job、2 组验证、1 个新模拟仓；基线只验证、未分配资金 |

根任务在空队列时只做过一次空 run-once 检查；本次非空任务由常驻定时 worker 自动处理。
17:33 Grok 将真实终态发到工作群；17:41 只读 list 复核仍仅此一份 completed 作业。

## 真实结果及含义

基线为 `paper_reversal_momentum_proxy_v2` + `momentum`，增强版加入 near_high_252。
历史窗口 2018-01-02 至 2026-09-08，当前静态 24 股名单，属于回顾研究，存在选池偏差，
不标作未见样本外或前瞻业绩。

| 指标 | 基线两因子 | 增强三因子 |
| --- | ---: | ---: |
| 累计收益 | 507.08% | 417.63% |
| 年化收益 | 23.16% | 20.91% |
| Sharpe | 0.936 | 0.913 |
| 最大回撤 | 33.01% | 31.93% |

增强版 DSR=0.957377821，最大已启用策略相关性=0.467554075，两倍成本检查通过；
两引擎日收益相关性 0.9999999999994164，终点 NAV 差 0.000502284 bps。
**增强版历史年化与 Sharpe 低于基线，只有回撤略改善。** 现行自动质检并未要求胜过基线，
因此其通过质检并自动进入模拟。这个结果证明接入和验证能实际运行，不证明发现了更好 alpha。

`forward_status=not_started`；本次未观察新仓自然成交。首个 routine 定时触发也尚未观察。
Grok 云端收到任务不保证离线 Mac 能及时执行；指令已要求保留待交付包并在下次恢复查询去重。
接收器对来源标记 `submitted_not_independently_fetched`，原文核验由 Bot 团队完成，接收器不会伪称自己重新抓取原文。

## 验证与入口

- Platform 受影响组合测试首次 116 passed；新增安全错误用例后 intake 最新 49 passed，
  ruff 通过。模拟执行聚焦集合 68 passed，与前述 116 有重叠，不相加。
- HQA 安装器 6 passed；根任务安装器与既有小型只读工具集合 19 passed，也不累加。
- 独立审查发现的定义归属竞态、暂停恢复与安装器预检问题已修复；相关反例验证通过。
  本地 pre-commit 审查通过后提交，未绕过 hook。没有全仓测试通过声明。
- Grok：左侧 **Hermes 日线投研** 看日报；**HQA-研究总监 → 对话详情 → 每日因子发现与本地验证** 看日程。
- 本地：[增强版我的策略](http://127.0.0.1:3001/zh/strategy-library?strategy=strategy-a75edc7e728285bd32b8b299)。

原始 JSON、失败诊断、安装与部署摘要保存在 [receipts（local artifact not published）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)；
界面证据为 [启用的例行任务（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md) 和
[首批群内结果（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。
