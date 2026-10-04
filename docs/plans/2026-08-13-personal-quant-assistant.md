# 个人量化助手收口计划

状态：**已被接班**。唯一现行计划是
[`2026-09-14-alpha-research-reset.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/plans/2026-09-14-alpha-research-reset.md)；本文只保留
2026-08-13 当时的收口事实与产品合同来源，不按未完成方框续写。
产品名：个人量化助手。编排层是 Hermes-quant-agent，领域后端是 ai-quant-platform。

`D-31` / `D-32` / `D-33` / `D-34` **不再是产品线、不再是默认入口、不再是下一切片名**。  
那些字符串只许出现在：（1）已经落地的代码/表/LaunchAgent 路径，（2）盖了「历史文件」印的旧文档。  
下一轮施工禁止再开 `D-35`。要加能力，改这一份，或另写一份并在 `docs/README.md` 里**替换**本文，不要并列。

## 1. 这台助手是干什么的

本机、单用户、模拟盘。每天做且只做五件事：

1. **盯盘**：行情、雷达、账户、异常，开口之前答案已在。
2. **复现**：论文或明确假设 → 可证伪因子/策略，收据说话。
3. **回测**：真数据、可复现实验命名空间，一次一收据。
4. **模拟盘每天跑**：只有你**挂上**的因子/策略自动跑信号和模拟成交。双引擎通过只进「已验证候选」，不等于挂上。
5. **看效果**：P&L、回撤、诚实失败写进明早摘要。失败假设要留下，明天不许装作没死过。

不是：发布级 Web Chat 产品、公开 composer、第三条研究厂、LLM 每天辩论下单、实盘。

## 2. 什么自动、什么算你已授权

值班、已挂上的模拟策略、评价：**始终自动**。没上实盘，这三件事不要被发布仪式或 live 级 kill switch 挡住。

研究分两截，禁止合成一句：

| 你做了什么 | 助手最多自动做到哪 | 默认停在哪 |
|---|---|---|
| 发来**论文、链接、截图、书面策略说明** | 读材料 → 代码 → 双引擎回测（平台回测器 + Qlib） | **已验证候选**。要进每天跑，须你说「挂上」，或你事先写明「过了就挂」 |
| 给一条还有效的**研究方向**（「持续挖美股量价反转」） | 提案或跑研究链；**同时最多 1 个作业** | 仍停在已验证候选。方向**不是**全权委托找材料、写码、过了自己挂仓 |
| 发来**视频** | 先抽规则。多数停下来问你 | 不构成第 4 步完成定义，不做视频 intake 主路径 |
| 什么都没给 | 禁止发明周期 | 只维护已挂策略 |

没有授权：五分钟 worker 不得发明研究作业。  
「过了就挂」必须是那一次材料或那一条方向上的明文，不能从「发了论文」推出来。

提取不出可证伪公式、股票池你没给、或对不上收据：停下来问你，或诚实失败。禁止用模型散文冒充「读过 / 回测过」。禁止用视频口播编一条因子再进候选。

纸面成交闸对**已挂上**的仓放开（kill switch 不再顺手冻死观察）。  
叙事闸仍关：模型散文、编股票池、无收据、口播编因子，都不算授权。  
「权限放到最开」仍不适用于：未挂上的因子进常驻模拟、LLM 直接改注册表、任何 live 路径。

## 3. 一个产品，不是一个页面

这是**一个助手**，不是三套厂。不是「只剩 `/hermes` 四个格子」。

- **聊天是遥控，不是第四套工作台**：形态是**本地 owner 的一条受管 Hermes 会话流**——自由输入、模型自选工具、事事有收据，不是「派研究/挂上」两个表单的白名单包装。常用动作仍是查三本账、派研究、挂上、暂停已挂仓；选中某条候选/仓只是把该 ID 附进下一轮上下文。公开 composer 与公开 `chat_write_ready` 仍关，这条流只属于本机 owner。
- **平台页是手，继续一等**：因子实验室、回测器、模拟盘、雷达、持仓地图都留着。聊天调它们，不取代它们。深页从收据钻进去，不是首页上的第二套厂。
- **三本账**：值班账（摘要/雷达/新闻）、研究账（材料、作业、**已验证候选**）、模拟账（**已挂上**的策略 + 限额试运行仓）。来源不再决定跑哪本账。候选不是挂上。

通道（目标，不是第 2 步已交付的样子）：

- 隔离预览 `:3002` 纸面页上的「聊天遥控」只核对两条命令，**不是** Hermes 网页已经能说话。
- `/hermes` 公开 composer 仍关。不要做临时网页 chat、Discord/TUI 桥、直连 Hermes 作曲家。
- Discord 走本机已装 Hermes。`hqa-remote` 装进 live Hermes 之前，Discord 仍可能走旧 D-33 enqueue（过了就挂）。装 skill 是第 3–4 步之后的通道对齐，不是另开产品。
- 微信是后接适配，不挡主线。

## 4. 现在已经有、但必须收口的零件

这些能力留下，产品身份拆掉：

- 真 Futu 行情、回测器、因子实验室、模拟账户、策略仓
- 论文入队机（旧称 D-33）和双引擎研究作业（旧称 D-34）都变成研究账的**来源适配器**
- 纸面试运行仓留下，改叫试运行仓；不再按来源分两套默认入口
- 收据、双引擎对照、`paper_only` 进不了 live registry：留下
- 本机 LaunchAgent 栈留下；服务寿命不绑 AI 终端

**兵器库（来源适配器推广到任意开源项目，2026-08-14 增补）：**
本机可以部署多个开源项目当「兵器」，Hermes 当统帅按需调用。三条纪律钉死：

1. 每个兵器包成 **MCP server / Hermes skill + 注册表条目**，输出必须落收据；注册表就是名单，会话系统提示注入名单摘要
2. 兵器结论只能喂**值班账和研究账的输入**，永远不碰模拟账写权——分析报告是观点，不是成交资格
3. 路由不靠模型自觉：工具描述写死触发条件 + 每类只留一把最好的 + 路由评测用例集定期回放，答复没有兵器调用收据就标记「未走兵器」
   首个试点：`daily_stock_analysis`（个股分析→值班账来源），部署与包装见 `docs/runbooks/arsenal-pilot-daily-stock-analysis.md`

这些先停，不再当 NEXT：

- Agent v0.2 公开 composer / 发布 Gate / 三仓干净 HEAD 候选仪式
- quark P2/P3、再开一条研究引擎、再开一条平行晨报
- 为了把 soak `1/10` 做成 `10/10` 而放宽对照或伪造观察
- 把 TradingAgents 式多空辩论当日常交易员

## 5. 施工顺序（通过本文之后才许动代码）

隔离施工：`${HOME}/programs/.worktrees/coo-unify/` 的 `refactor/coo-unify`，空库 `quantplatform_coo`。\
live `:3001` / 正式 `quantplatform` / 已有试运行仓观察，没有单独授权不要切。

| 步 | 开不开 | 做什么 | 完成的样子 |
|---|---|---|---|
| 0 | 已完成 | 本文 + 文档收口 | `docs/README.md` 只指向本文；旧 D-xx 计划盖历史印 |
| 1 | **已完成（隔离语义）** | 解冻纸面观察 | 隔离栈上，已挂上的 `automation_managed + paper_only + allocated` 仓能在 `kill_switch=true` 时成交并记账；live 仍关。预览种子成交不是每日观察，种子市值差不是策略效果 |
| 2 | **已完成（隔离语义）** | 聊天当遥控 | 派研究和挂仓是两条命令；双引擎默认停在已验证候选。`:3002`「聊天遥控」可核对。**不是** Discord / Hermes 网页已经遥控同一本正式账；隔离 `hang` 仍是文件账演示仓，不是 Artifact CAS 正式挂仓 |
| 3 | **已完成（隔离语义）** | 一本模拟账 | 隔离 `hang` 只收带源码/artifact digest + 宇宙 + factor 的候选，开出来的仓绑定该 digest，不再 mint AAPL/MSFT/momentum。无 digest 的旧演示仓拒新挂。本分支 D-33 `run_once` 默认停在已验证候选，不再自动落地。**不是** Artifact Registry 正式挂仓，也不是 live LaunchAgent / `:3001` 已切；第 2 步那条无 digest 演示仓仍是化石 |
| 4 | **已完成（隔离语义 + 正式桌面，2026-08-15）** | 一本研究账 | 派研究接真作业。隔离第二条双引擎通过后，GET `/assistant/remote/book` 会自动收成已验证候选。材料 intake 缺公式或缺股票池失败，不会发明宇宙。挂上是另一条命令，必须绑 digest。隔离已挂上 `artifact-447141c1b769e8ee`（`private-identifier-020`）。种子/无 digest 仓标化石，不计官方观察 P&L。视频只抽规则、多数停问；持续方向最多 1 作业且停在候选。正式桌面是三本账，`:3002` 默认首页接线远程账，不是 `/desk-preview` 假数据 |
| 5 | **路径已落地，等真观察日** | 评价进摘要 | `hqa ops digest` 拒收种子市值差（含未自报 `price_kind` 的种子与全同 hex 假 digest，可选 `HQA_OPS_DIGEST_BOOK_URL` 回调账本核 sleeve↔digest，fail closed）；只收已挂仓观察收据或诚实失败。还没有足够的真观察日日历，禁止用预览种子或空仓顶上。**观察日只能由 live 已挂仓产生，驱动见下面「每日观察驱动」** |

### 每日观察驱动（2026-08-16 增补，H2 收口后）

live 旧 D-33/D-34 自动厂已停：`agent-v0.2-backend.env` 里
`QS_D34_WORKER_ENABLED=false`、`QS_FACTOR_AUTOMATION_MODE=false`、
`QS_FACTOR_AUTOMATION_AUTO_LAND=false`（原值备份在 `*.pre-h2-backup`）；
live mandate `mandate-51e37fae…` 已 revoke（version 7）。停厂后旧车道再无新作业、
再无自动落地；4 个旧 D-34 canary 仓已停（stopped）并标化石
（`fossil_reason=not_book_bound`），在 `/assistant/remote/book` 的 `fossils`
里可见，不计 `hung_count`、不计官方观察 P&L。

**已挂仓每天跑的唯一正式驱动**是独立的观察 LaunchAgent
`com.aiquant.d34-paper-cycle`（脚本 `scripts/run_d34_paper_cycle.sh`，调用
`quant-system d34 paper-cycle`；模板默认**不加载**）。当你明文挂上一条绑
digest 的候选后：

1. 先书面核对 mandate 仍是 revoked、`QS_D34_WORKER_ENABLED` 仍是 false
   （研究厂不随观察一起醒）；
2. `launchctl load -w ~/Library/LaunchAgents/com.aiquant.d34-paper-cycle.plist`
   开始观察日；停止观察用 `unload -w`，与研究厂无关。

**禁止**把 `QS_D34_WORKER_ENABLED=true` 当观察开关——worker-once 本体是旧研究厂
（会排队研究作业、激活 canary），mandate 若再被激活会整套醒来。paper-cycle 命令
不碰 mandate/job/registry/docker/LLM（有测试锁死）。这条路径不会误跑无 digest /
未挂上的仓，闸门链条：

1. `reconcile_remote_book` 每次都 `quarantine_fossil_sleeves`：凡是
   `automation_managed` 且不在远程账 candidates 里的仓一律标化石
   （无 digest → `digest_less`，种子 → `preview_seed`，有 digest 但未经账本挂上
   → `not_book_bound`）。
2. 成交闸 `hung_sleeve_eligible`（`execution/paper_observation.py`）要求
   `allocated + running + automation_managed + paper_only + 64-hex 源码 digest
   + fossil≠true + official_observation≠false`；化石/已停/无 digest 仓一律拒。
   测试锁定：`test_paper_observation.py` 的 stopped / not_book_bound /
   digest_less / manual / preview_seed 用例。
3. factor-automation 的自动落地开关保持关；`QS_PAPER_ACCOUNT_AUTO_PROCESS_PENDING_ORDERS_ENABLED=false` 不变。

在 live 官方已挂数（`/assistant/remote/book` 的 `hung_count`）为 0 的日子里，
不制造观察日：不给隔离 `:3002` 挂 cron、不拿种子或空仓顶第 5 步。
隔离 `private-identifier-020` 是语义证明，不是正式观察日来源；隔离栈保持手动预览
（`coo_unify_preview.sh start/stop`），不绑终端当生产。

每做完一步：neat-freak 只改**现行**文档（本文、README、指南、运维），不要往历史计划里追加「现已上线」。

## 6. 红线（下次写代码时看不到就会再跑偏）

- `live_trading_enabled=false`。任何因子、试运行仓、收据都没有 live 升级操作。
- 常驻模拟只跑**已挂上**的因子。已验证候选、候选文件、模型散文、ticker 像不像，都不能进每天跑。
- 双引擎通过只进**已验证候选**。进每天跑必须另有「挂上」，或该次材料/方向上明文「过了就挂」。
- **挂上必须绑定该候选的源码 / artifact digest**（双引擎收据或等价 CAS）。禁止 `StrategyConfig.create` 一条与候选无关的演示策略充「已挂上」。
- 持续方向最多同时 1 个研究作业，默认停在候选，不得自己找材料、过了自己挂仓。
- 没有授权：禁止发明研究作业，只维护已挂策略。没有「每周槽」。
- 视频不是第 4 步完成条件。先抽规则，多数停下来问。禁止口播编因子进候选。
- 模型说搜了网 / 读了论文 / 看了视频 / 回测过 / 成交了，必须有无正文收据；没有就失败，不许 `mark_succeeded`。
- 公式或股票池抽不出来：停下来问你，或诚实失败。禁止推断宇宙。
- 不重放已经 apply 过的正式库 migration（028–033 等）。新库 `quantplatform_coo` 从 001 顺序来。
- 不改部署镜像 `data/_runtime/agent-v02-work/`。不自动推 `main`。
- 手工 Scene-B 和任何 **live** 资格仍走 Gate 1/2/3。纸面每天跑不走这三道人闸。
- 四只 ETF 上的好看回测不是横截面结论。扩大宇宙是研究账的事，不是另开产品。

## 7. 代码化石（先别改名，以免更乱）

允许暂时存在、禁止当成产品宣传：

- 目录/模块：`quant_system/d34/`、`hqa/factor_automation*`
- 表：`d34_mandates`、`d34_experiment_jobs`、`d34_canaries`…
- LaunchAgent：`com.aiquant.d34-worker`、factor-automation driver
- 路由：`/api/hermes/mandates`、`/api/hermes/canaries`

对外文案用：研究作业、试运行仓、模拟账、研究账。  
改名是第 2–4 步做完以后的清洁工，不是现在的主线。

## 8. 明确不做

- 不把视觉大改当成第 3–5 步的完成条件。信息架构设计可以并行；**前端编码等第 3 步「挂上绑 digest」成立后再铺**，否则会把演示仓画进正式桌面
- 不新开公开 Web Chat / composer / 第四套工作台来「补完遥控」
- 不把 live soak 金丝雀迁进 `quantplatform_coo`
- 不把 quark / 期权 / Polymarket 提升成助手主线
- 不把 Codex/Claude 设计会话当成施工队改 live `:3001`

## 9. 前端信息架构（设计可并行，编码跟第 3 步）

现在的默认侧栏是：Hermes 工作台、晨报、盯盘、模拟交易、持仓地图、期权筛选器、期权雷达、买方期权、AI 新闻、设置。盯盘一页里是行情浏览、市场横截面、亚洲雷达；旧 URL 仍进同一页。期权工具、Polymarket、Agent Studio、策略目录、因子实验室 / 回测器 / 实验不进默认栏，路由还在，设置页有实验室深页入口。Hermes 默认顶栏只留三本账，会话/任务/审批是深页。模拟交易页仍把遥控、运维、开仓表单、手动下单、历史回放堆在一页。

视觉大改若要做，桌面按三本账收，不要按旧产品线收：

| 账 | 首页上是什么 | 深页（手） |
|---|---|---|
| 值班 | 安全、摘要、雷达异常、要你处理的 | 晨报归档、行情浏览 |
| 研究 | 请求 / 作业 / **已验证候选**、诚实失败 | 因子实验室、回测报告、实验、论文收据 |
| 模拟 | **已挂上**的仓、P&L、账本 | 持仓地图、限额、暂停/恢复 |

约束（设计稿里就要写死，否则会画成第四套厂）：

- 候选和已挂上必须是同一条工件的两个状态，不能画成「研究台一张表 + 模拟盘再开一仓」
- 「聊天」在桌面上是**右栏常驻的本地 Hermes 会话流**（同一助手：自由输入、工具收据、`挂上`仍要 digest），不是公开 composer，也不是把输入包成「派研究/挂上」表单；顶栏保留这两条命令当快捷键。选中策略行只把该候选/仓 ID 附进下一轮上下文
- 视觉打样走隔离预览的一次性路由 `/zh/desk-preview`（假数据一律标预览态，禁止当今日效果），定稿后再并入正式桌面；打样蓝图是 2026-08-14 拍板的「桌面 blotter + 右栏会话」示意图
- 期权 / quark / Polymarket / Agent Studio 降为杂项或设置里的实验室，不进默认五件事
- 种子市值差、夹具候选，设计稿里标成预览态，不当「今日效果」
- 正式桌面已接线远程账，作为 `:3002` 与 live `:3001` 默认首页。`/desk-preview` 仍是标了预览态的打样，不当今日效果
