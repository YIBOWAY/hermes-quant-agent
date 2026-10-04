# AGENTS.md

Rules for AI agents working in this repository.

## 2026-09-20 Phase2 执行授权

主人已明确批准更新现行计划并完成整个 Phase2、整理两仓文档及删除明确失效且可恢复的材料。按 `docs/plans/2026-09-14-alpha-research-reset.md` v3.2 §8/§12 执行；本范围替代历史“一片停止”、禁止修改 paper 路径及 paper 候选逐项人审的限制，但不能替代计划要求的数据、代码审核、双引擎与质量证据。自动切换/晋级尚未满足条件时记录技术阻断，不重复索取已有授权，不擅自宣告通过。实盘、远端推送、正式迁移、手工模拟周期、删除真实数据/失败证据仍不在范围内；旧候选不得批量启用。采用状态只看本轮收据，不把授权当成已上线。

## 2026-09-09 Grok Bot 持续研究授权

主人明确要求正式接入 Grok Bot 七角色投研团队，取消此流程的逐条人工研究确认，完成
发现、回传、自动回测、多因子验证与合格新版本模拟。专用 `hqa-research-intake` 的本地
owner-only policy 是该持续授权的开关；范围内无需再请主人提供每条公式、批准每个作业
或提交因子代码。该入口允许 Bot 依据原始资料提出白名单公式，由本地编译、冻结和验证。
本段对该入口替代下文旧的“仅 same-chat 给齐材料”“持续方向最多一作业停候选”和
“不得修改 paper_cycle.py”的限制，后者只放开本次新 definition 日程接线所需窄修。
旧候选不批量启用；不恢复 hang_if_pass/hang_preauthorization，不伪造 Hermes 身份，
不降低 DSR0.95/相关0.7/1bp+5bp，不手工跑或补造正式周期，不碰实盘或推远端。
对用户称为“自动质检”；细节见 `docs/runbooks/grok-bot-research-team.md`，实际状态见本轮收据。

## 适用范围与完成标准

- 本文件适用于所在 checkout；其他 worktree 的规则不自动继承。遵循实际加载的全局、父目录规则；当前明确请求决定本次范围，项目安全边界按下文适用场景执行。
- 解释、诊断、审查默认只报告；明确要求实施时，完成范围内已授权的可逆本地工作和相关验证。仅缺少会实质改变结果的信息或下一步超出授权时询问；已给授权不重复索要。
- 「没有自动 NEXT」「每一步」限制未授权的后续计划，不中断当前明确授权的任务。达到本次完成标准后停止；发现任务外问题只报告，不自动修复、扩测或收尾。
- 下文历史状态、HEAD、计划接班点属于注明日期的记录；涉及续接计划、部署或运行态结论时按当前 checkout 和证据核对。纯规则/文字任务无需检查进程或执行运维命令。

## Project Role

> 记录基线：本 checkout 的 AGENTS.md 原提交为 2026-09-05 (`2c827e8`)。下文进度与运行状态保留为该版本记录，
> 不是本次重新验证的现况，也不是执行后续操作的授权；各段已有日期仍是对应事件日期。

- 这是本机**个人量化助手**的编排层。领域后端是
  `/Users/sunyibo/programs/ai-quant-platform`。
- **现行研发计划：** 由 `docs/README.md` 指向 `docs/plans/2026-09-14-alpha-research-reset.md`；2026-09-20 主人批准按v3.2完成整个Phase2与文档整理，不再沿用上一轮“修正后停止”。切换须满足计划的真实验收，不能仅凭计划文字通过。以下 OP 状态属于历史记录，不是当前施工队列。
  续接计划或改产品代码前先读 `docs/README.md`。`D-31`/`D-32`/`D-33`/`D-34` 不是产品线，不是 NEXT。
  OP0–OP5 的最新 repair 已在两座 `overnight-repair-op45` 具名 worktree
  完成本地提交；2026-08-25 已 ff-only 集成到两仓 main。Platform
  审计前功能基线为 `8b7463e`，最终审计修复基线为 `b94be32`；HQA 调度/消费
  产品代码锚点为 `15e9c4c`，Platform OP1r 锚点为 `43321bb`，现役物理 EV/
  除息证据代码锚点为 `a307b77`，真实浏览器工作流锚点为 Platform
  `9d0efee`/`b0615fd` 和 HQA `d51e376`。当前
  source/mirror HEAD 必须现场重查。source 仍为
  **READY_FOR_REVIEW（不是 SEALED/PASS）**，
  正式 034 已唯一一次应用，Platform/HQA 两个 deployment mirror 已 ff，HQA wrapper
  与新 research worker 已安装，旧两 label 已退役；Platform `4e7c2c4` 已让
  local-trust composer 与 connector 共用 synthetic digest，`26176f4` 又封住
  local mutation/composer 关闭时的假 ready；`3d87e9d` 让 local trust 在
  release/local-trust 交叉状态中明确优先，绝不投影 public/release 授权。现行接班点
  是计划 §13.41；运行态 readiness 必须现场重查，不得把 dated health 当永久事实；
  没有自动 NEXT。
  d489 历史分配台账缺口已按 §13.38 用唯一 correction 修复，经济状态/现金未变；
  今后其他正式修账仍需另授权。
  不开新 mandate；除主人给齐材料的 same-chat 单作业外不发明研究；旧候选不批量启用；
  不手搓真实观察周期、不推远端、不改 DSR 0.95 / 去重 0.7 / 1bp+5bp。
  不碰 `paper_cycle.py` 与 sleeve 执行路径（本条为历史约束；按顶部 2026-09-20
  Phase2 执行授权与计划 §8 A1，经审核代理与收据可修改 paper 路径）。21:00–23:30 +08 禁止镜像
  fetch/ff 与 kickstart。收据禁止打印 token 明文。
- 助手只做五件事：盯盘、复现、回测、**已启用模拟运行**的策略每天跑、看效果。
  今日盯盘、已启用策略、评价必须自动。新 same-chat 日线因子研究固定给定公式，
  双引擎及准入检查通过后自动分配 $10,000 并启用模拟运行；`hang_if_pass` /
  `hang_preauthorization` 已从生产与 wire 删除，不得恢复。聊天研究必须有 note、
  formula 与 ordered universe；缺材料同聊追问且 0 入队，充分材料同一 operation
  只生成一个 job；准入不通过保留 verified 并显示原因。持续方向最多 1 个作业且停在候选。
  视频只抽规则、多数停问，不是研究账完成条件。没有授权禁止发明周期。
  聊天的结构化 Platform result 绑回原 Hermes session；新研究自动启用仍绑定候选 digest，
  `/library` 保留历史候选与失败后的手动启用。复杂组合、盘中与期权策略不冒充已支持，
  禁止演示仓充数。旧 D-33 产品入口已删除，不得从内部 namespace 重建。
  实验室/回测/模拟盘仍是一等页面。正式桌面先走设计，不要把演示仓画进去。
- 正常启动：部署镜像里的 `bash scripts/local_mac_stack.sh start`。
  服务寿命不绑 AI 终端。Hermes 更新只用
  `~/.hermes/scripts/hqa-hermes-update.sh check|apply`。
- 只许在主 checkout 或 `/Users/sunyibo/programs/.worktrees/` 下有名字的
  worktree 里改代码。`data/_runtime/agent-v02-work/` 是部署镜像：只许
  fetch/ff，不许 edit/commit/rebase/push。
- 本批源码已从 `.worktrees/overnight-repair-op45/` 集成到两仓 `main`；这些 worktree
  只保留为历史施工位，不是 NEXT。`coo-unify` 仅是旧隔离预览，也不是当前 NEXT。
  没有单独授权不要切 live soak / `:3001`。
- 主人对可逆的本地开发、配置、测试、测试数据和本地提交有持续授权。
  实盘、自动推 `main`、不可恢复删除仍要另外开口。
- quark P2/P3、公开 Web Chat、平台 Phase 15 都不是现行主线。

## Safety Rules

- `live_trading_enabled=false`。因子、试运行仓、研究收据都没有 live 升级操作。
- 常驻模拟只跑**已启用模拟运行**的因子。已验证候选和模型散文不能进每天跑。
- 期权推荐是只读快照：周一至周六 22:00 自动更新，页面也可启动同一套后台
  策展扫描；工作日扫跟踪的 34 标的，周六宽宇宙另存，正式页最多显示 20 条。
  sample 不得写入正式 earnings/VIX/IV history；IVR 未满 30 个正式 session 时显示
  积累中但不阻断推荐。卖方 EV 使用物理测度对数正态期望赔付，缺事件真值或
  covered-call 除息真值仍诚实排除；详细合同见现行 runbook/receipt，不从旧 OP1 公式施工。
- 观察日只由已加载的 `com.aiquant.d34-paper-cycle` 日历触发
  （06:15 周二–周六信号；22:25 周一–周六成交；机器须在线）。
  关机错过不补跑、不许 kickstart 手搓，缺席如实记录。
- 没有授权禁止发明研究作业，只维护已启用策略。主人给齐 note/formula/ordered
  universe 的 same-chat 请求已授权唯一 research-only 作业；缺项仍 0 入队。没有「每周槽」。
  仅双引擎通过不等于已启用；新 same-chat 作业还须通过上文准入并有实际启用收据
  （"实际启用收据"为历史口径；现行按顶部 2026-09-20 Phase2 授权与计划 §8 A2 的分级配置收据执行）。
  持续方向不是全权委托。
- 模型说搜了网 / 回测过 / 成交了，必须有无正文收据；没有就失败，不许把 Run 标成功。- 不要重放已经 apply 过的正式库 migration（028–034 等）。034 已在备份与
  restored-sibling rehearsal 后向正式库唯一一次 apply；新动作前先核 live 元数据。
- 不要绕过 `paper_trading`、`live_trading_enabled=false`。
  `kill_switch` 冻实盘/真危险。已启用模拟运行的策略仓走 `QS_PAPER_OBSERVATION_ENABLED`
  （默认开）；`emergency_stop` 或 `live_trading_enabled=true` 仍冻纸面成交。
  隔离预览：平台 worktree 里 `bash scripts/coo_unify_preview.sh start|stop`，
  端口 `:8876` / `:3002`，库只许 `quantplatform_coo`。
  预览种子成交证明的是冻结账户能记账，不是每日观察；种子市值差不许写进摘要。
- 旧候选 promotion 和任何 **live** 资格仍走三道人闸（公式确认、源码 CAS、diff/commit）。
  显式 `verify-from-registered` 只为 exact source-adapter 已覆盖的注册 paper 因子生成
  current-session 双引擎收据并写 verified candidate，不走旧 Gate 1–3，也不授权启用模拟运行；
  上述注册因子验证产生的候选仍只由主人在 `/library` 另点 digest 动作启用；
  不覆盖上文新 same-chat 作业通过准入后的自动启用规则。
  已启用策略的观察日只由 `com.aiquant.d34-paper-cycle` 日历触发。禁止 kickstart /
  手动 `paper-cycle` 手搓真实周期。`--as-of` 只许配 `--dry-run`。
- 规范候选在平台仓 `data/agent_run/agent/candidates`（只可用 `QS_AGENT_OUTPUT_DIR` 改）。
  `legacy_unbound` 永不授权。
- 机会结论不能升级成交资格。只许用精确的平台 signal/execution ID 连动作。
- 平台投影不得伪造缺失的 Hermes Run/event/provider/approval/stop 事实。
- 本地 `chat_write_ready` / composer 在 `local_trust` 下已开；
  `public_chat_write_ready`、`public_write_authorized` 与 `release_authorized` 保持关。
- 假 Hermes adapter 只许用在密封测试。
- `IntentPayloadStore` 拥有加密正文；平台禁止 `import hqa`。payload CLI 是
  `python -m hqa.intent_payload_cli`。retention cron 必须 `--no-agent`，
  禁止 provider/HTTP/数据库/交易调用。

## Local Commands

- HQA 全套（非逐片默认）：`./.venv/bin/python -m pytest`（必须用 venv 的
  `python` 入口；用于 HQA 源码/安装恢复、实际消费的跨仓契约广改或正式 release 验收；
  普通源码改动按受影响路径验证）
- Install Hermes wrappers: `bash scripts/install.sh`
- Persistent Mac stack:
  `bash /Users/sunyibo/programs/Hermes-quant-agent/data/_runtime/agent-v02-work/ai-quant-platform/scripts/local_mac_stack.sh start`
- Controlled Hermes update: `~/.hermes/scripts/hqa-hermes-update.sh check` then explicit `apply`
- Platform CLI: `/Users/sunyibo/programs/ai-quant-platform/ai-quant/bin/quant-system`
- live 前端在部署镜像里用 `next start` 读取就地 `.next`。该目录 `next build` 失败时，
  报告构建错误及「`.next` 可能已被覆盖，重启存在失败风险」，依据资产检查说明是否已确认；
  不把可能写成已发生，也不只报「仍是旧 HTML」。仅有瞬时失败证据且重复构建安全、在授权内时
  原样重试一次；否则报告原因与未验证项。成功构建前不要 kickstart / restart frontend。

## Collaboration

- 续接计划或改产品代码时，先由 `docs/README.md` 定位现行计划，再读有关段落；不要从旧计划未勾选的方框推断进度。
- 按结论所需核对 git、相关测试；只有涉及运行态或部署时才核对正在跑的进程。
- 验证按改动因果链选必要的聚焦 pytest/vitest、lint/type/build 或最小真实只读 smoke；
  不把这些检查全部串成固定步骤，也不默认跑 HQA + Platform 两仓全套。Platform 全套留给
  整批冻结、共享基础设施广改或正式 release。已有红灯列明失败项；只有实际比对后才能写
  「精确失败集合未扩大」，存在失败时不能写「全套通过」。规则/文字改动以 diff 审查为主。
- 保留工作区里别人的改动，不要回滚无关文件。
- 没有 `.codegraph/` 就跳过 CodeGraph；平台仓有。
- 完成现行计划的一步且结果改变记录事实时，只同步直接受影响的现行计划、`docs/README.md`
  或相关指南/架构段落。主人要求整理/收尾时才使用 neat-freak，范围仍以本次请求为准；不自动扩到
  两仓规则、全部历史计划或记忆。历史计划正文不追加「现已上线」；本次影响到的封存提示或
  现行指针错误可修正文件头。Codex 记忆只有主人明确授权时才通过
  `memories/extensions/ad_hoc/notes/` 提交更正说明。
