# 项目与 Hermes 的关系、更新困难和重构建议

审查时间：2026-09-21，北京时间；末轮取证约 11:03。

这是一份审查与建议，不是已经实施的新架构。除本报告和测试产生的临时测试状态外，本轮未修改产品代码、运行配置、数据库业务记录或服务，也未更新 Hermes、执行研究/交易、安装自动更新日程或推送远端。

## 1. 先给结论

**保留 Hermes 的使用价值，停止把量化项目的长期生存建立在修改 Hermes 内核上。**

推荐最终结构是：量化平台自己拥有研究作业、回测、评价、模拟账户与执行日历；官方 Hermes 负责对话、通用工具与可选的研究协助；两者通过明确的小接口连接。Grok Bot 是另一个研究材料入口，不应成为另一本业务真账。

本机并非一个“装了几个 Hermes 技能”的轻集成。目前同时拥有：

- 官方 Hermes 根源码；
- 带 43 个相对官方额外提交的 Hermes 运行分支；
- HQA 编排工程；
- Platform 量化工程；
- HQA 和 Platform 的部署副本；
- 独立安装的 Hermes 桌面应用；
- 两套实际指向同一份定制源码、但依赖不同的 Hermes Python 环境。

因此每次升级已经接近维护一个小型 Hermes 衍生版本。更新失败不只是按钮不好用，也不只是保护太严。

**对上次建议的修正：** “把桌面版和量化版分开”可作为过渡措施，但不能成为全部方案。只多装一份软件，若仍共用代码路径、Python 环境、会话数据库或定时任务，问题还在。最终应消除对私人内核补丁的主要依赖，而不是永久维护两份复杂 Hermes。

## 2. 审查范围与证据强度

本次检查了：HQA/Platform 主仓与部署副本版本、当前 Hermes 根源码和运行分支、双方接口实现、Hermes 自定义差异、安装包元数据、Python 实际导入路径、macOS 服务定义与状态、Hermes cron 配置、只读健康接口、数据库表名和数量，以及官方插件/API 文档。

必要验证执行了四个 HQA 测试文件：更新器、Hermes Run 适配、受管理会话、兼容性。没有触发模型调用或研究作业。

结论分三层：

1. **现场事实**：本轮命令、文件、进程、只读接口直接证明。
2. **代码推导**：从调用和协议可推导的依赖或失效条件；未用停服制造故障。
3. **架构建议**：建议怎样改，不冒充已验证的新实现。

不是全站 UI、每个策略数学正确性、券商权限或真实新模型对话的全面验收。没有以审查名义重跑整批财务研究。研究业务进展以现行收据为依据，并标明未独立重算。

## 3. 现场版本与运行状态

| 对象 | 本轮观察 | 意义 |
|---|---|---|
| HQA 主仓 | `9c070c2` | 与它的部署副本相同 |
| Platform 主仓 | `5eefada0` | 与它的部署副本相同 |
| Hermes 官方根源码 | `7c97343950`，2026-08-25 提交 | 更新提示通常对照这里 |
| Hermes 定制运行源码 | `fddc1851c2` | 当前 CLI、网关及桌面后台都存在通往它的路径 |
| Hermes 网关健康 | `{"status":"ok","platform":"hermes-agent","version":"0.20.5"}` | 当前服务能响应，不能据此证明所有业务正常 |
| Platform 对 Hermes 的只读状态 | `connected=true`、`chat_write_ready=true` | 本地聊天连接当前报告可用；本轮未发送消息验证 |
| 正式服务 | Hermes、backend、frontend、connector、模型代理均在运行 | 不是只有源码而没有服务 |
| Hermes 两个源码目录 | 各有 26 个 tracked 文档/技能修改 | 更新器当前必然停止以保留这些修改 |
| 最近本地 upstream 引用 | `3d0bdce9…`；与本地相差 14,437 个提交 | 本轮末尾 `check --no-fetch` 观察；不是对远端永远最新的保证 |

昨日用来检查冲突的固定官方快照是 `9573f44c…`，版本 0.21.3，距安装基线 13,533 个提交。下面有关新协议的代码比较都绑定这个固定快照，不能混成对之后每个提交的实测。

近期 Platform/HQA 已有很多新功能发布，而 Hermes 运行源码仍停留在 8 月。这是两个项目生命周期已经不同步的现场证据。

## 4. 先把几个名字翻译成人话

| 名称 | 在你的电脑里实际做什么 |
|---|---|
| Hermes Desktop | 独立安装的聊天窗口，另起自己的后台进程 |
| Hermes Gateway | 常驻后台，负责 API、消息渠道及 Hermes 定时任务 |
| HQA / Hermes-quant-agent | 本项目：桥接脚本、聊天任务协调、部分定时业务、结果记录、安装与更新等 |
| Platform / ai-quant-platform | 网页、行情、研究、回测、评价、模拟账户和执行的主要实现 |
| connector | 从平台待办记录中取出聊天命令，再交给 Hermes 的常驻程序 |
| Run | Hermes 的一次执行，不等于研究已通过，更不等于已经成交 |
| MCP / 插件 | Hermes 官方提供的扩展方式，可把量化工具接进去，不必改 Hermes 核心文件 |
| 部署副本 | 真正在提供日常网站服务的代码副本，和开发时修改的主仓分开 |

代码中某个类叫 `OfficialHermesHttpAdapter`，不代表它现在兼容原版官方 Hermes。它实际上要求本项目定制出来的协议，见第 7 节。

## 5. 实际关系：不是一条链，而是四条链

### 5.1 网站里的 Hermes 聊天

```text
量化网站聊天框
  → Platform 接收请求
  → 调 HQA 保存提示词正文
  → Platform 写聊天命令记录
  → connector 领取命令
  → 调 HQA 的 hermes_run_cli
  → HTTP 调定制 Hermes 网关
  → Hermes 调模型、执行工具、保存会话/Run
  → Platform 查询状态并投影回网页
```

如果对话中发起研究，还会继续：

```text
Hermes 运行上下文
  → HQA chat_research_cli
  → Platform 研究作业与校验
  → 独立 worker 计算
  → 结构化结果绑定回原对话
```

依据：[composite_turn_submit.py](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/hermes/composite_turn_submit.py#L234)、[connector_cli.py](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/hermes/connector_cli.py#L91)、[run_lifecycle_port.py](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/hermes/run_lifecycle_port.py#L91)、[hermes_run_adapter.py](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/hqa/hermes_run_adapter.py#L1044)、[chat_research_cli.py](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/hqa/chat_research_cli.py#L119)。

这条链有实际保护价值：避免重复执行、保留断线后的执行状态、把结果准确回到对应会话。但它同时把一个人的聊天请求变成跨多个记录系统的流程，维护成本很高。

### 5.2 Grok Bot 研究入口

```text
Grok Bot 研究材料
  → ~/.hermes/scripts/hqa-research-intake.sh
  → Platform external_intake_cli
  → 本地研究材料、作业、验证结果
  → macOS 定时 worker
  → 回测/评价/自动质检
```

安装路径里有 `.hermes`，但这个入口脚本实际直接调用 Platform 的 Python 模块，**不经过 Hermes Agent 的聊天执行循环**。不能因为脚本名称带 HQA、目录带 Hermes，就说它必须靠 Hermes 模型执行。

这说明把业务能力从 Hermes 内核移走，不是推倒重建。项目已经有一条很重要的独立业务路径。

依据：[已安装入口（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[external_intake.py](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/research/external_intake.py#L878)、[当前 Grok 指南](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/runbooks/grok-bot-research-team.md#L1)。

### 5.3 模拟执行与日常任务

- 正式模拟周期由 macOS `com.aiquant.d34-paper-cycle` 的日历触发，调用 Platform。它不必等待 Hermes 聊天完成。
- 外部研究 worker 也由 macOS 每 300 秒唤起，是否实际处理取决于队列和政策；进程当前 `not running` 不表示定时服务坏了。
- 但 Hermes 的 `cron/jobs.json` 里还启用了 **12 个 HQA no-agent 作业**，包括期权采集、日报、雷达、通知、兼容性检查等。`no-agent` 只是说不让模型执行，它们仍由 Hermes 网关承载。

所以现在是三套调度并存：macOS、Hermes cron、Grok 云端例程。并存本身不是错误；同类本地业务分散在其中，才使停止 Hermes 的影响范围不直观。

依据：[本机 cron 配置（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[paper-cycle 启动脚本](https://github.com/YIBOWAY/ai-quant-platform/blob/main/scripts/run_d34_paper_cycle.sh#L1)、[已安装 external worker（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。

### 5.4 模型访问还有一条“暗线”

Platform 的晨报周月总结、市场研判、部分研究说明复用 `RollupLlmClient`。默认模型地址是 `127.0.0.1:8645`，由 `hermes proxy start --provider xai` 提供。

这不是聊天 API 的 8642 端口，是另一个服务。但它使用同一个 Hermes CLI 安装链路。因此即使研究任务和行情后台可以独立运行，模型登录与摘要仍可能受 Hermes 安装故障影响。

默认值及服务启动已核对；未用真实模型请求验证所有消费者，也未把“独立于聊天”写成“独立于 Hermes 的一切”。

依据：[rollup_llm.py](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/brief/rollup_llm.py#L1)、[代理启动脚本](https://github.com/YIBOWAY/ai-quant-platform/blob/main/scripts/run_hermes_oauth_proxy.sh#L1)。

## 6. 最严重的发现：桌面、源码、环境和版本显示混在了一起

### 6.1 现场查到了什么

```text
/Applications/Hermes.app
  Info.plist / app.asar package.json：0.17.0
  打包的 electron-main.mjs：文件时间 2026-07-23

桌面实际后台进程
  ~/.hermes/hermes-agent/venv/bin/python -m hermes_cli.main serve ...

该 venv 的包登记：hermes-agent 0.19.0
  editable 安装 → .claude/worktrees/v2-integration
  实际 import hermes_cli.__version__ → 0.20.5

网关自己的 .venv
  包登记：hermes-agent 0.20.5
  editable 安装 → 同一个 v2-integration
```

两套环境的依赖还不同：

| 项目 | 桌面/默认 CLI 所用旧 venv | 网关所用 .venv |
|---|---|---|
| 包登记 hermes-agent | 0.19.0 | 0.20.5 |
| 实际源文件版本 | 0.20.5 | 0.20.5 |
| aiohttp | 3.14.1 | 3.14.3 |
| mcp | 1.26.0 | 2.0.0 |
| openai | 2.24.0 | 2.24.0 |

这不是凭文件夹名字推测，已经分别用两套 Python 的 `importlib.metadata` 和 `hermes_cli.__file__` 核对。

安装包的确切上游构建提交未取得；0.17.0 是实测打包元数据，不宜据此猜测它包含哪些 0.17 功能。但明确能证明：它不是随着最近几次 Git 拉取而重建的安装包。

### 6.2 为什么“关于”可能看起来已经更新

安装包里的 `resolveHermesVersion()` 会读取根源码 `hermes_cli/__init__.py` 的版本，再显示给用户；读取不到才退回 `app.getVersion()`。

因此，根源码显示 0.20.5，不等于桌面窗口的程序包也更新到了同一版本。两件事在界面上被合成一个数字。

依据：[实际打包代码](/Applications/Hermes.app/Contents/Resources/app.asar.unpacked/dist/electron-main.mjs:19093)、[默认 CLI 启动器（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)、[旧环境源码映射（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。

**对此前交付的纠正：** 我以前将“Git 已更新、CLI/健康接口/关于页版本一致”称作桌面完整更新，证据标准不够。它没有证明 GUI 安装包已更新，也没有证明桌面所用 venv 的依赖同步完成。这不是本次才新发生的错误，不能继续沿用那个验收口径。

### 6.3 实际影响

- 更新网关环境，未必更新桌面后台环境。
- 默认 `hermes` 命令走旧 venv，和显式网关 Python 的路径不同。
- 两边可能运行同一源码，却因依赖版本不同出现不同结果。
- 只看一个版本号无法判断真正更新了什么。
- 直接装新版桌面，不一定会消除旧的环境重定向。

这是应优先修复的安装结构问题，早于“设一个自动更新定时器”。

## 7. 你维护的究竟是多大的 Hermes 定制版

比较同一官方基线 `7c97343950` 与当前集成 `fddc1851c2`，不把一万多官方提交混入统计：

| 差异范围 | 文件数 | 新增行 | 删除行 |
|---|---:|---:|---:|
| 生产 Python | 13 | 5,248 | 365 |
| 测试 | 23 | 7,861 | 73 |
| 文档/配置等 | 6 | 489 | 0 |
| 总计 | 42 | 13,598 | 438 |

这些是文本差异，不是复杂度评分，不能把测试行数当作生产负担。但 **13 个核心 Python 文件的修改** 已经足以说明它不是几份技能配置。

最重的部分：

- `gateway/platforms/api_server.py`：新增 3,216 行、删除 293 行。
- `gateway/durable_runs.py`：新增 1,315 行。
- `tools/approval.py`：新增 313 行、删除 16 行。
- 还涉及会话上下文、模型执行回执、终端/代码执行停止行为，以及网页搜索相关扩展。

这些修改确实解决过问题：重复提交、会话延续、确认对象错配、停止后还启动工具、重启后丢失状态等。不能把它们当作无意义垃圾删除。

**但把它们长期缝进一个高速重构的上游内核，是更新难度不断上升的主要原因。** 新版把 conversation loop、terminal、approval 等拆进了新模块；旧补丁仍落在旧位置，Git 无法代替人决定新位置的等价行为。

昨日隔离候选 `${HOME}/programs/.worktrees/hermes-update-20260920` 仍保留未完成合并。15 个冲突路径既有内容冲突，也有文档目录搬迁；不能简单称“15 个小冲突”。

## 8. 官方现在已具备部分能力，但不能直接替换

官方 API 文档和固定快照代码已经具备持久重复提交识别、会话历史载入、执行状态、停止与运行模型信息；其插件文档也建议外部项目通过独立插件/MCP接入，并说明 9 月内部模块拆分。见 [API Server](https://hermes-agent.nousresearch.com/docs/user-guide/features/api-server)、[插件开发](https://hermes-agent.nousresearch.com/docs/developer-guide/plugins)、[MCP](https://hermes-agent.nousresearch.com/docs/user-guide/features/mcp)。

这削弱了“必须永远自己改内核”的理由，但不证明新旧协议等价。

| 能力 | 当前本地依赖 | 官方固定快照/文档 | 推荐处理 |
|---|---|---|---|
| 同一提交重复到达 | 自定义 Run Store 与 `idempotent_replay` | 新 API 用 `replayed`、`Idempotency-Replayed`；文档说明有限保留时间 | 由连接层翻译，业务作业去重仍由 Platform 保证 |
| 运行能力判断 | 顶层 `durable` 六项 `supported/grounded`，特定证据字符串 | 能力输出结构不同，没有该自定义顶层块 | 重写能力适配，不伪造六项全绿 |
| 会话续接 | `managed_run_sessions`、独立根会话/压缩后会话身份 | 官方支持历史载入与会话串行，但旧自定义字段不是其声明 | 用真实会话续接用例验证，再决定保留何种映射 |
| 确认某个工具执行 | `challenge_id + action_digest` 与分阶段持久事实 | 官方使用 `request_id` 等字段 | 匹配实际所需保证；不可仅改字段名声称语义等价 |
| 停止 | 本地标准状态 `stopped` 与分层回执 | 官方区分 stopping/cancelled/interrupted 等 | 连接层映射；“已请求停止”不当作“已经退出” |
| 历史事件 | 本地持久事件序号与 snapshot | 官方流式事件行为不同 | 业务历史留在 Platform；确有聊天重放需要的部分定向验证 |
| 同聊研究来源 | 定制注入 `HERMES_PLATFORM_*` | 未发现同名官方来源注入 | 用真实插件上下文或服务器绑定实现，不能让模型随口填写身份 |

本轮做了一个纯结构探针：从官方固定提交的能力响应取顶层字段，输入本地能力判断器，结果是：

```text
upstream_capability_top_level_keys=
['object', 'platform', 'model', 'auth', 'runtime', 'features', 'endpoints']
local_required_durable_block_present=False
local_adapter_for_upstream_shape=False ('durable_block_absent',)
```

这是结构不兼容的实证，不是实际启动官方新版后的完整验收。证明的是“原封不动替换会撞上当前校验”，不是“官方没有任何可靠性能力”。

依据：[本地兼容合同](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/hermes/agent_v02_hermes_compatibility.v1.json)、[能力判断器](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/hqa/hermes_run_adapter.py#L119)、固定官方源码 `9573f44c:gateway/platforms/api_server.py` 与 `api_server_runs.py`。

## 9. 数据归属：哪些可以拆，哪些不能草率拆

| 数据或事实 | 当前主要所有者 | 最终建议 |
|---|---|---|
| Hermes 对话、消息、压缩历史 | Hermes `state.db` | 继续归 Hermes，迁移要保留历史 |
| 本地自定义 Run/审批事件 | Hermes `durable_runs.db` | 过渡期留存；新路径不必复刻整套私有数据库 |
| 网站聊天命令与会话映射 | Platform PostgreSQL | 保留必要的请求/来源映射，削减重复状态翻译 |
| HQA 工作流与加密提示词正文 | HQA 私有运行目录/系统钥匙串 | 逐项明确用途后合并或保留，不直接删除旧记录/密钥 |
| 研究提案、验证文件、试验记录 | Platform 多个研究存储模块 | 应成为业务事实中心，统一作业关联与读模型 |
| 模拟现金、持仓、流水、已启用策略 | Platform 正式账 | 绝不能跟着 Hermes 软件回滚，也不能由聊天文字代替 |
| Grok 云端研究进度 | Grok 云端文件/对话 + 本地回传 | 云端可提出材料；本地结果以实际任务和验证记录为准 |

本轮只读 SQLite 观察：`state.db` 约 45.3 MB，含多个消息来源；`durable_runs.db` 约 4.7 MB，54 条 Run（44 succeeded、8 failed、2 stopped）。这些只是库中记录数量，未逐条追溯是否历史测试或真实业务，不能换算成 44 个研究成功。

**风险是多种事实跨多处保存，而不是数据库多就一定错。** 聊天命令、模型执行、研究作业本来可以是不同对象。应先删掉没有业务价值的重复协调，再决定存储合并，不能把所有状态硬塞成一个“成功/失败”。

## 10. 对现状的具体评价

### 10.1 值得保留

- Platform 已经承载真正的量化能力，Hermes 不是行情、回测或账本的唯一实现。
- Grok intake 和模拟周期具有独立进程入口，可自然成为新的稳定边界。
- 多数跨仓调用通过 HTTP 或子进程，未发现 Platform 生产 Python 直接 `import hqa`；不是所有层都无序互相 import。
- 对重复提交、未知结果、历史来源、模拟资金的约束具有业务价值。
- 最近研究收据明确保留失败与 PARTIAL，没有把测试通过等同于盈利策略。
- 主仓与部署副本当前版本相同，部署目录的用途有边界。

### 10.2 应当直说的问题

**第一，项目有一部分在维护“通用 Agent 运行平台”，超过个人量化助手的实际需要。**

现场源码规模：HQA 72 个 Python 文件约 39,435 行；Platform `hermes/` 59 个 Python 文件约 50,652 行。后者包括发布、候选、canary、命令、运行、审批、绑定与投影等多类模块。

行数不是定罪证据，也包含类型、文档和多条路径；但结合一条聊天跨多个子进程与数据库、以及 local-trust 对旧发布流程的绕行，足以构成强烈的减法信号。

**第二，“Official”命名掩盖了一个私有协议。**

代码依赖六项自定义 durable 能力、定制 fork 身份和环境选择器，却把适配器命名为 Official。维护者很容易以为官方升级应当直接兼容。命名应表达实际关系，而不是表达最初愿望。

**第三，local-trust 是减轻旧复杂度的绕行，但未真正减掉复杂度。**

它用合成身份代替发布/候选仪式，旧 authority、release、admission 结构仍被当前链路引用。不能直接删表，但可以逐个移出单用户热路径。企业发布治理与研究质量校验是两回事：前者可简化，后者涉及真实业务正确性。

**第四，纯程序任务寄居聊天软件，形成不必要的停机联动。**

12 个启用的 HQA cron 都是 no-agent。Hermes 升级、模型软件的停止排空，仍会影响这些任务。程序任务本来可由已有 macOS/Platform 调度直接运行，不必另造一个调度平台。

**第五，个人规则直接改进 vendor 源码，必然反复挡更新。**

两边各 26 个文件内容属于真实用户偏好，不能 reset 掉。它们应放到用户可维护的规则、独立技能/插件目录。对内置同名技能的覆盖顺序要按实际版本验证，不能假设复制文件就生效。

**第六，更新验收的对象没有说清楚。**

当前 updater 只同步定制 runtime 的依赖，未打包或替换 `/Applications/Hermes.app`；默认 CLI 又从旧 venv 启动。版本显示来源、实际执行环境和安装包已经分离。

**第七，自动回滚的承诺应收窄。**

当前备份是 Git bundle，回退主要是两份源码和 Python 依赖。代码里没有整份会话库、运行库与配置的协调快照。若新版本改变持久数据格式，只回旧代码未必能恢复。不能把“源码能退”包装成“应用与所有状态一定能退”。这是一项能力缺口推导，未制造实际数据损坏。

**第八，追逐 main 的提交数不是用户需要的更新体验。**

过去更新结束前远端又前进一两笔，就追加一轮。用户真正需要的是拿到一版完整、可用、版本清楚的软件。以后应该按明确发行版本更新，显示“已安装版本/可用发行版本”，而不是必须把高速开发分支剩余提交数追成零。

### 10.3 也要纠正可能过度的批评

- 不能说本项目只剩过度工程：研究、账本、真实数据接入和恢复逻辑都有价值。
- 不能从 15 个冲突断言 0.21.3 绝对不可用：这是尚未适配，不是已证实无法适配。
- 不能说所有接口都是私有的：HTTP、会话及许多工具能力来自官方；私有的是附加语义和身份绑定。
- 不能把本轮通过的连接测试当成最新官方兼容测试；它们主要验证旧自定义合同。

## 11. 更新器和昨天的快捷方式，究竟有用到什么程度

当前更新器已有实用能力：锁定单次操作、保存 Git 备份、候选合并与聚焦测试、绑定提交后快进、安装依赖、重启、检查健康、回退。最近源码还修正了“先清理再写成功收据”问题，当前是先写 applied 收据，清理失败单独记录；不能拿旧故障说当前仍完全没修。

但它还不是适合直接定时运行的完整产品更新器：

1. 有个人 tracked 修改就停止，不知道怎样保留这 26 份偏好。
2. 合并失败统一归为 candidate_merge_conflict，未必是普通文本冲突。
3. 它安装 runtime `.venv`，而默认重启命令来自 `which hermes`，可能是另一个旧环境。
4. `/health` 只要求 `ok/healthy`，不比对目标 build、所需契约或桌面包版本。
5. Git bundle 不是全部运行数据备份。
6. Desktop 安装包不在更新动作中。
7. 没有在当前自动流程里证明避开正在进行的研究/定时程序；过去曾有排空超时。

依据：[更新配置](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/hqa/hermes_update_cli.py#L70)、[健康验证](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/hqa/hermes_update.py#L350)、[更新/回滚实现](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/hqa/hermes_update.py#L414)。

桌面上的 [更新 Hermes.command（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md) 只是这个程序的便捷入口。它能省去记命令，不能消除上面的问题。本轮不修改这个入口，也不把它称作已经实现自动更新。

## 12. 方案比较与推荐

| 方案 | 优点 | 根本代价 | 结论 |
|---|---|---|---|
| A. 保持现在的内核分支，再加自动 merge | 当前功能保留最多 | 冲突仍需理解内部语义；定时任务无法解决 | 不作为长期方向 |
| B. 个人 Hermes 与定制运行版彻底分装 | 个人桌面可先独立升级 | 仍需维护定制版；必须拆环境、数据和日程 | 推荐作为过渡 |
| C. 官方 Hermes + 小型官方接口适配 + Platform 业务中心 | 长期更新成本低；可换聊天/研究入口 | 要做一次真正的协议与数据归属整理 | **推荐最终方向** |
| D. 移除 Hermes，自建通用 Agent/桌面 | 最大控制权 | 自己接管对话、压缩、工具、登录、重试等广泛维护 | 除非确认不再需要 Hermes，否则不推荐 |

**我的选择是 B 过渡到 C。**

最终可以保留独立的个人 Hermes 与项目 Hermes 配置，但它们都应使用官方发布的软件；项目差异放在外部工具/插件和量化平台。两份配置不等于两份长期修改内核的代码。

如果网站内完整聊天是你的主要用法，应保留网站聊天，通过小适配层调用官方 API，而非强迫你改用外部窗口。如果某些精细操作（例如精确消息 fork）暂时无法等价，可显式显示旧会话只读/能力暂不可用，不能静默丢历史或伪造成功。

对于实际工具接入，优先复用已有 Platform CLI/API。需要跨多个 Agent 共用时再提供薄 MCP 封装；需要真实会话上下文时用官方插件。不要先新建庞大 MCP 平台再寻找用途。MCP 只负责连接，不能代替去重、任务落库和业务结果核验。

## 13. 建议保留、迁移、退出的清单

| 项目 | 处理建议 |
|---|---|
| 行情提供者、研究定义、两种回测、评价、模拟账 | 保留并作为中心；本轮不评价每个模型是否有效 |
| 业务请求去重、资金动作唯一性、未知结果恢复 | 保留；这些不属于可随意去掉的聊天仪式 |
| Hermes 官方会话/运行能力 | 优先直接采用；差异由连接层承担 |
| 私改模型循环、工具 spawn、审批内部结构 | 优先寻找官方等价，逐项撤出私人补丁 |
| `HERMES_PLATFORM_*` 来源注入 | 迁到可信插件上下文或服务器绑定；绝不改成让 LLM 自报 ID |
| HQA 业务函数 | 按领域逐步并入 Platform，暂保留薄命令入口防止日程断裂 |
| HQA 私有生命周期与多个发布 authority | 对单人本地热路径做删减；先核引用和历史数据，再退役 |
| 26 份直接修改的 vendor 规则/技能 | 提取为用户侧、独立维护的规则/技能；确认加载优先级 |
| 12 个 no-agent Hermes 日程 | 迁到已有 macOS/Platform 日程，每项只留一个实际执行者 |
| Hermes xAI 登录代理 | 明确为可替换的模型访问依赖；不能指望仅换聊天接口便消失 |
| 旧 Hermes 数据库和研究证据 | 留存可查；新旧格式不兼容时分开运行，不能双写同一库 |
| 现有测试 | 保留业务行为用例；替换绑定私有字段的旧协议测试，不以删除断言换绿 |

## 14. 实施顺序：每一步有用户能理解的结果

### 第一步：把“到底在运行哪一份”整理清楚

建立简短、可读的安装清单：桌面包版本/构建、后台版本、唯一 Python 环境、数据目录、服务入口。解除旧 venv 指向定制源码的隐式关系，但必须先安排好现有进程切换。

保存个人修改为独立的可恢复材料，分类为偏好、真正修复和业务扩展；不要直接 stash 后永远忘掉，也不要为了 clean 删除。

完成结果：桌面、CLI、服务能各自报告真实版本；更新目标清楚；用户不用猜哪个目录是真的。

### 第二步：使个人桌面具备独立更新条件

安装完整官方 Desktop/运行环境到明确位置。过渡期间，旧项目运行版继续服务量化网站。新旧版本需要不同的有效数据目录、端口和服务身份；仅用 profile 名称不同，不足以自动保证版本级隔离。

历史聊天按可验证的导出/迁移方式保留；迁移未证明之前，通过旧实例只读查看，不让新旧不同版本同时写同一个 `state.db`。凭证迁移使用受支持方式，不复制或打印 token。

完成结果：个人桌面确实是官方新版；退出或更新它不影响项目已有执行；现有聊天仍能查到。

### 第三步：用官方 API 接通一条完整量化聊天路径

从一个最小完整用例开始：读取账户事实 → 发送一条消息并继续同一会话 → 提交一次范围内研究材料 → 查询真实作业结果并返回同一聊天。

这个阶段验证真实协议差异：重复同一提交不创建第二个作业、断线后能找回状态、停止按实际退出记录、重启不把未知当成功。测试使用临时账户/作业环境，不能用手工正式成交来验收软件连接。

新的连接层与原版官方 Hermes 测试，通过之后才逐项撤旧内核补丁。若官方缺少不可缺的底层行为，优先外部插件或小型上游改进；临时小补丁应写明删除条件，而不是把新冲突继续堆进旧大文件。

完成结果：业务能力基本保留，更新 Hermes 不再要求同时修改它的模型/工具内部代码。

### 第四步：把本地业务日程与模型入口分清

迁移那 12 个 no-agent 日程到现有系统，避免重复执行。研究作业状态归 Platform，Grok/Hermes 都只提交和查询。迁移时核对下一个自然运行时间，不补造错过的正式周期。

模型访问继续走现有可配置客户端，明确哪个代理承载哪种登录。是否更换为直接模型 API，要看真实可用授权、功能与费用，不能预设完全等价。

完成结果：Hermes 聊天暂时关闭或升级时，行情、既定研究计算和已启用模拟策略的日程仍按各自条件运行。

### 第五步：减少 HQA 与 Platform 之间没有必要的来回

逐项处理业务归属。优先减少一次请求中重复启动 Python、重复读取配置、重复核身份的环节；把单用户发布治理移出常用聊天路径。保留跨进程带来的实际凭证/恢复好处时说明原因。

不要先做全仓改名或新框架。旧入口可暂时转调新位置，但要有明确退出日期/替换范围，避免留下永久双实现。

完成结果：普通聊天和研究故障可以从一个业务作业号追到原因，不需要先对齐三套“谁说了算”的状态。

### 第六步：再启用真正的自动更新

建议产品行为：

- 自动检查官方发行版；日常只在空闲的合适时段安装已经验证可用的发行版。
- 一次更新绑定一个确定版本；安装过程中官方又提交代码，不追加追逐。
- 桌面应用和项目运行环境各有自己的更新单元与可恢复版本；不能只拉 Git 然后把 UI 版本号当作安装成功。
- 安装前保留配置和必要持久数据的可用恢复点；数据格式升级需有对应恢复方式。
- 有工作正在进行就延后，更新失败就维持可用版本并简短通知。自动程序不自行猜测如何解决核心代码冲突。
- 成功以软件实际版本和最小真实功能为准；通知写“已从 A 更新到 B”，失败写“旧版仍可用/哪一项未完成”。

日程的具体时间不是架构重点。可以每天检查、每周选择一次空闲窗口更新；继续尊重既有 21:00–23:30 排除时段。现阶段不实际创建该日程。

## 15. 更新前必须解决的具体缺口，不是新增一堆流程

最小需要回答的是这几件事：

1. 新版是装到哪里、用哪个 Python、读哪份数据？
2. 用户原有规则与历史对话还在吗？
3. 网站能读账户、继续会话、提交且只提交一个研究作业吗？
4. 断线/停止/重启之后，状态是否真实，业务是否会重复？
5. Hermes 更新时，模拟执行和其他本地程序是否被意外带停？
6. 出错能恢复哪一部分，不能恢复哪一部分？

这些是用户可观察结果，不需要继续扩成通用企业发布平台或每次跑两仓全套。一次性跨接口迁移应充分验证，后续小更新按实际变化范围检查。

## 16. 我不建议现在做什么

- 不建议立刻全自动拉取官方 main 并让模型自动解决所有冲突。
- 不建议继续为把“落后提交数”变零而反复重启。
- 不建议把那 26 份个人修改当垃圾丢弃。
- 不建议为了兼容官方，把业务质量判断、重复执行控制或未知结果处理删掉。
- 不建议为了摆脱 Hermes 再自研一套完整通用 Agent。
- 不建议把财务研究仍 PARTIAL 的问题，通过更换 Agent 名称或更多角色包装成完成。

这些是建议，不是本报告新增的项目禁令。

## 17. 已验证、未验证与任务外观察

### 本轮实际执行

```text
./.venv/bin/python -m pytest \
  tests/test_hermes_update.py \
  tests/test_hermes_run_adapter.py \
  tests/test_hermes_managed_session.py \
  tests/test_hermes_compatibility.py -q

进程 exit_code=0；进度输出有 1 个 s（跳过）。
同一选择的 collect-only 原文：221 tests collected in 0.03s。
```

项目和命令的重复 quiet 设置抑制了通过数摘要，本报告不伪造 `N passed` 原文。测试通过只支持这些现有模块，不证明原版 0.21.3 已兼容。

现场只读接口：

```text
GET http://127.0.0.1:8642/health
{"status": "ok", "platform": "hermes-agent", "version": "0.20.5"}

GET http://127.0.0.1:8765/api/hermes/gateway
connected=true
chat_write_ready=true
live_trading_enabled=false
```

`http://127.0.0.1:8765/health` 返回 404；未把错误路径当作 backend 已停服，正确的业务只读端点可以响应。

未执行真实模型聊天、生产停止/恢复、新研究、正式账务修复、更新或新版本数据迁移。没有重跑 Phase2 的数学/金融验证。官方新接口仅做固定源码与文档对照，没有在正式数据上试运行。

### 任务外但应如实记录

- `com.aiquant.brief-auto-archive` 最后退出码为 1；当前不在运行。说明最近一次执行有失败记录，不能据此断言所有晨报均不可用。本轮不继续追查与修复。
- connector 当前在运行，但历史 `last exit code=1`；不是当前必然异常。网站只读状态仍报 ready。
- 近期 Phase2 收据明确：有限工程链路通过，正式 owner 新准入未启用，未来窗口、自然采用和原 OSAP 数据缺口仍有未完成部分。不能把安装升级当成这些业务问题的解决。

依据：[09-20/21 实施收据](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-09-20-phase2-implementation.md#L144)。

## 18. 建议的决策

如果由我替你做方向选择：

**同意“官方 Hermes 可独立升级 + 量化业务独立拥有事实和执行 + 薄接口连接”这个目标，采用过渡分装、逐条替换旧内核补丁的迁移方式。**

先让个人桌面摆脱混合安装，再把项目连接从私人协议迁到当前官方能力；把纯程序日程移出 Hermes，把 HQA 收缩成必要桥接。保留有用的计算与账本，不保留仅因为过去写过就继续背负的通用 Agent 治理结构。

这比继续逐次大合并更接近你真正要的结果：你使用量化助手和 Hermes，而不是定期扮演两个软件的维护人员。

本报告只交付判断与处理方案；实施仍是后续独立任务。
