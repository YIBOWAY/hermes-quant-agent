# 浏览面升级实施计划（Kimi K3 + Kimi Code swarm 交接）

> **历史施工计划，不是 NEXT。** 当前翻转卡在 `/collection`；`/library` 已占用为
> 已验证候选库和 digest-bound 进入模拟盘动作面；当前没有 `/reports` 路由。

- 日期：2026-08-18
- 设计依据：`docs/superpowers/specs/2026-08-18-browse-surfaces-design.md`（先读）
- 施工仓：`${HOME}/programs/ai-quant-platform`，分支 `feat/browse-surfaces`
- 执行者：Kimi K3（Kimi Code CLI，swarm 模式只用于阶段 P2）
- 授权追加（2026-08-18）：主人授予**审美自主权**（硬约束除外，见 §7.1）
  与**会话全权**（`/yolo`）；终态须在 `127.0.0.1:3005` 起预览供主人直接查看。
- **本计划不是 HQA 现行计划的一步**；现行计划是
  `docs/plans/2026-08-19-op-series-iteration.md`。

## 1. 执行环境事实（2026-08-18 调研）

- **Kimi K3**：Moonshot 2026-07 发布的 2.8T MoE（激活 104B），1M token
  上下文，长程编码是长板（Arena 前端榜第一；DeepSWE 67.3）。官方推荐
  harness 是 Kimi Code CLI（`/model` 选 `kimi-k3`）。
- **Agent Swarm**：Kimi Code 的 `AgentSwarm` 工具按「模板化条目提示词」
  扇出子代理（K3 Swarm 上限 300），有序返回结果、限流时挂起、支持按
  id 断点续跑。TUI 在输入区上方实时显示 queued/running/suspended/
  completed/failed。斜杠命令：`/swarm on|off`、`/swarm <任务>`。
- **实操共识（Reddit/DEV 等）**：swarm 只适合真正可切分的宽任务；串行
  推理用单 agent 更快更省。已知失败模式=边界冲突（两个子代理改同一文件）
  与幻觉并行放大。K3 单体的已知毛病：过度动画、乱加依赖、局部改动做成
  全量重写、忽略 loading/空态/错误态。
- **本计划的对策**：只有 P2 用 swarm，且每个条目有**互斥文件所有权**；
  接口契约在扇出前由主代理冻结并提交；全局编译/测试收口在 P3 由主代理
  串行完成；提示词里显式压制 K3 的已知毛病。

## 2. 禁区与护栏（写进每个提示词）

1. 只许改动本计划「文件所有权矩阵」列出的文件。**绝对不碰**：
   - `Hermes-quant-agent/data/_runtime/agent-v02-work/**`（部署镜像）
   - `src/frontend/lib/api.generated.ts`（生成物）
   - `/desk` `/watch` `/backtest` `/strategies` `/factor-lab` `/brief`
     `/hermes` 等现有路由的页面与组件（导航三件套的加法除外）
   - 任何后端 Python/SQL、任何 `.env`、任何 git 已有未提交改动
2. 不新增 npm 依赖；动效用纯 CSS 或已有 `motion` 包。
3. 同源读数只用 `lib/api.ts` / `lib/briefRollup.ts` 既有函数；
   禁止发明端点、字段、查询参数——不确定就先读源码核对。
4. 指标必须与 run/digest 锚点同屏；无收据渲染诚实空态；sample 来源
   必须带 `DataSourceBadge`。禁止投资建议式措辞。
5. 遵守平台仓 `AGENTS.md`（先读）与其 Definition of Done：诚实报告
   改动文件与跳过的验证；不弱化测试；不回滚他人改动。
6. 同一工作包**失败两次就停**，报告原因，不许反复冲撞。
7. 本地提交允许，**禁止 push**。

## 3. 阶段结构

| 阶段 | 模式 | 内容 | 完成闸 |
|---|---|---|---|
| P0 侦察 | 单代理（建议 `/plan`） | 读平台 `AGENTS.md`、设计文档、`lib/api.ts` 相关类型、`globals.css` 令牌、`navConfig.ts`、`brief/rollup` 现状；`git status` 确认基线；建分支 | 基线三命令绿：`type-check` `lint` `test`；不相关脏文件已登记且不碰 |
| P1 契约 | 单代理 | W0：数据装配层 + 组件 Prop 契约 + 导航加法（详见 §4） | W0 自测绿 + 全局 `type-check` 绿 + **提交**（扇出前必须落盘） |
| P2 扇出 | **swarm**（并发 ≤4） | W1–W5 五个互斥工作包并行 | 每包自验收通过；冲突=违规 |
| P3 集成 | 单代理 | 缝合接缝；全局 `type-check`/`lint`/`vitest`/`build`；本地栈在跑则跑两个新 e2e，否则诚实记录跳过 | 四命令全绿 |
| P4 自审 | 单代理 | 对照设计文档 §8 验收清单逐项核对；分事务提交；输出终报；起 `:3005` 预览并打开浏览器 | 清单全勾或逐项说明；无未登记 diff；预览可访问 |

## 4. 工作包与文件所有权矩阵（互斥，冲突即违规）

**W0（P1，主代理串行）**

```text
src/frontend/lib/researchLibrary.ts        # 画廊数据装配纯函数 + 类型导出
src/frontend/lib/researchLibrary.test.ts
src/frontend/lib/reportsStream.ts          # 流合并/去重/分组纯函数 + 类型导出
src/frontend/lib/reportsStream.test.ts
src/frontend/lib/navConfig.ts              # 只加 library / reports 两项
src/frontend/lib/navConfig.test.ts         # 只加对应断言
src/frontend/components/library/contracts.ts   # W1/W2 组件 Prop 接口（冻结）
src/frontend/components/reports/contracts.ts   # W3/W4 组件 Prop 接口（冻结）
```

W0 硬性要求：动手前先核对 `getBacktestDetail().metadata` 里
strategy/factor 关联键的**真实键名**（读平台仓
`src/quant_system/backtest/pipeline.py` 持久化路径，或 curl 一条真实
run），并把结论写进 `researchLibrary.ts` 顶部注释；候选卡字段同理核对
`lib/api.generated.ts` 中 `AgentCandidatesResponse` 的实际结构。

**P2 swarm 五包（每包只许创建/修改自己名下文件）**

| 包 | 文件 | 内容 |
|---|---|---|
| W1 | `components/library/FlipCard.tsx`、`components/library/ResearchAssetCard.tsx` | 翻面容器（点击/键盘/reduced-motion）+ 卡正反面（按 contracts.ts） |
| W2 | `components/library/LibraryWorkbench.tsx`、`app/library/page.tsx` | 服务端取数 + 画廊/表格切换 + 过滤搜索 + 空态 |
| W3 | `components/reports/ReportIssueCard.tsx`、`components/reports/ReportsPeriodRail.tsx` | 刊头卡 + 主题手风琴 + 期导航 rail |
| W4 | `components/reports/ReportsStream.tsx`、`app/reports/page.tsx` | 流容器 + 分类标签 + 滚动加载哨兵 + 按需拉全文缓存 |
| W5 | `tests/e2e/library.spec.ts`、`tests/e2e/reports.spec.ts`、`tests/e2e/navigation-layout.spec.ts`（仅加法） | Playwright 用例（getByRole 优先） |

每包自验收：`npx vitest run <自己的测试>`（若有）+
`npx eslint <自己的文件>` 通过；**不要求**全局 type-check（P3 收口）。

## 5. 验证命令（平台仓根目录）

```bash
npm --prefix src/frontend run type-check
npm --prefix src/frontend run lint
npm --prefix src/frontend run test
npm --prefix src/frontend run build
# e2e（需本地栈在跑；未跑则记录跳过）
npm --prefix src/frontend run test:e2e -- library reports navigation-layout
```

注意：主 checkout `npm run dev` 默认占 `127.0.0.1:3001`，与常驻栈的
live 前端同端口。**验证以测试与 build 为主**；确需手看页面用
`(cd src/frontend && npx next dev --hostname 127.0.0.1 --port 3005)`，
用完即停。

## 6. 主人操作步骤（Kimi Code 侧）

1. `cd ${HOME}/programs/ai-quant-platform && kimi`
2. `/model` 选 `kimi-k3`
3. `/yolo on`（跳过工具审批）；想全程无人值守再加 `/auto on`
   （连结构化提问也自动处理）
4. 粘贴 §7.1 主提示词（P0–P4 由它串行推进，P2 它会自己用 AgentSwarm 扇出）
5. 看 TUI 进度；子代理 suspended（限流）时等它自动重试，不用干预
6. 结束时它会在 `127.0.0.1:3005` 起预览并自动打开 `/library` 与
   `/reports`；人工验收后再决定合并/推送/部署镜像 ff（本计划不授权这三项）
7. 成本提示：swarm 明显更费额度（K3 输出 $15/MTok 量级）；本任务
   扇出仅 5 个条目、并发 4，属小规模扇出

## 7. 交接提示词

### 7.1 主提示词（整段粘贴给 Kimi Code）

```text
你是本次前端施工的主代理，工作目录 ${HOME}/programs/ai-quant-platform。
任务：实现两个新浏览面——/library 研究资产收据卡画廊、/reports 周报月报
阅读流。分五个阶段执行，只有 P2 允许使用 AgentSwarm 扇出。
本会话已由主人开启全权模式（yolo）：工具调用不必请求批准，也不要中途
停下来问主人——用你自己的判断决策，并把关键取舍写进终报。唯一例外：
与「硬护栏」冲突时立即停下报告，不许自行突破。

第一步（P0，建议先进 plan mode）：
1. 通读以下文件，禁止跳读：
   - 本仓 AGENTS.md（工程护栏与 Definition of Done）
   - ${HOME}/programs/Hermes-quant-agent/docs/superpowers/specs/2026-08-18-browse-surfaces-design.md（设计文档）
   - ${HOME}/programs/Hermes-quant-agent/docs/superpowers/plans/2026-08-18-browse-surfaces-kimi-swarm.md（本计划：阶段、文件所有权矩阵、禁区）
   - src/frontend/lib/api.ts（只看 StrategyMetadata/FactorMetadata/
     BacktestSummary/BacktestDetailResponse/AgentCandidates 相关段）、
     src/frontend/lib/briefRollup.ts、src/frontend/lib/navConfig.ts、
     src/frontend/app/globals.css（QUANTUM_CORE 令牌）、
     src/frontend/components/ui/primitives.tsx、
     src/frontend/app/brief/rollup/[publicId]/page.tsx
2. git status 登记已存在的未提交改动：那些文件属于别人，全程不碰、不暂存。
3. 跑基线：npm --prefix src/frontend run type-check && npm --prefix
   src/frontend run lint && npm --prefix src/frontend run test。
   基线不绿就停下报告，不许带病施工。
4. git checkout -b feat/browse-surfaces

审美自主权（主人明确授予）：
设计文档分两层。硬层逐字执行：§2 目标/非目标、§4.2/§5.2 数据契约、
§4.5/§5.6 诚实空态、指标锚点同屏、DataSourceBadge、§7 测试要求、
中英双语。软层（§4.3/§4.4/§4.6/§5.3/§5.4/§5.5 的视觉细节、布局、
动效参数、组件拆分、文案措辞）是方向不是枷锁：允许并鼓励你带着自己的
审美与前端判断改进乃至超越，但守住克制底线——禁止打字机/音效/视差/
自动轮播/循环脉冲，动效全部尊重 prefers-reduced-motion，强调色少而精，
数字排版不加修辞。若你重划组件结构：目录级边界不变（components/
library/**、components/reports/**、app/library/**、app/reports/**、
lib/researchLibrary*、lib/reportsStream*；tests/e2e 只新增 library/
reports 两个 spec，navigation-layout.spec.ts 只加断言），P2 扇出条目的
文件清单由你相应改写并保持互斥。阶段纪律保留：契约先行、只有 P2 扇出、
集成收口、同一工作包失败两次就停。你行使自主权做的主要偏离，逐条写进
终报并给理由。

硬护栏（不可协商，违反即失败）：
- 绝对禁触：部署镜像 data/_runtime/agent-v02-work/**、
  lib/api.generated.ts、一切后端 Python/SQL、.env、现有路由页面组件
  （navConfig 三件套加法除外）、git 里他人未提交改动。
- 不新增 npm 依赖；动效用纯 CSS 或已有 motion 包。
- 取数只用 lib/api.ts 与 lib/briefRollup.ts 既有函数；不确定的字段/键名/
  查询参数必须先读源码核对，禁止凭猜测编写；把核对结论写成代码注释。
- 每个指标必须与它的 run_id/digest 锚点同屏渲染；查不到收据就渲染
  诚实空态；sample 来源必须挂 DataSourceBadge；不写投资建议式文案。
- 中英文案齐备（组件内 copy = { en, zh } 模式 + getServerLocale）。
- 允许本地 git commit（信息用英文、说清 why），禁止 git push、禁止合并
  回 main。

P1（单代理）：实现 W0（researchLibrary.ts/.test.ts、reportsStream.ts/
.test.ts、navConfig 两文件加法、library 与 reports 的 contracts.ts 组件
Prop 契约）。动手前必须先核对 getBacktestDetail() metadata 里 strategy/
factor 关联键的真实键名（读 src/quant_system/backtest/pipeline.py 或
curl 一条真实 run）与 AgentCandidatesResponse 实际结构。完成后全局
type-check 绿 + 新增 vitest 绿，然后 commit（这是 P2 扇出的基线）。

P2（唯一允许 swarm 的阶段）：用 AgentSwarm 把计划 §7.2 的五个条目提示词
（或你重划后的互斥版本）扇出为子代理，并发上限 4。每个条目只拥有自己
名下文件；若某条目需要改别人的文件，让它把诉求写进结果说明，由你在 P3
处理，绝不允许越界。收齐结果后逐条核对自验收声明。

P3（单代理）：缝合接缝（import 路径、Prop 对齐、样式统一），跑全套：
npm --prefix src/frontend run type-check / lint / test / build，全绿为止。
若 curl -s http://127.0.0.1:3001 有响应（本地栈在跑），再跑
npm --prefix src/frontend run test:e2e -- library reports navigation-layout；
栈没在跑就在终报里如实记录 e2e 跳过。

P4（单代理）：对照设计文档 §8 验收清单逐项核对并在终报给出证据（文件/
测试名/命令输出摘要）；分逻辑提交（契约、library、reports、e2e 可分开）；
输出终报：改动文件清单、测试输出摘要、跳过的验证、审美自主权偏离清单
及理由、假设清单。最后给主人起预览：
(cd src/frontend && npx next dev --hostname 127.0.0.1 --port 3005)
保持运行（绝不占用 3001），然后执行
open http://127.0.0.1:3005/library 和 open http://127.0.0.1:3005/reports
打开浏览器，并在终报末尾写明：预览已就绪、两个地址、dev 进程怎么停
（Ctrl+C 或 kill）。不合并、不推送，等主人验收。
```

### 7.2 AgentSwarm 条目提示词（P2 扇出用，五条）

每条开头拼接同一段**公共前缀**：

```text
【公共前缀】你是 feat/browse-surfaces 分支上的并行子代理之一，工作目录
${HOME}/programs/ai-quant-platform。先读
${HOME}/programs/Hermes-quant-agent/docs/superpowers/specs/2026-08-18-browse-surfaces-design.md
与 src/frontend/components/library/contracts.ts、
src/frontend/components/reports/contracts.ts（W0 已冻结的 Prop 契约）、
src/frontend/app/globals.css（QUANTUM_CORE 令牌）、
src/frontend/components/ui/primitives.tsx。
铁律：只许创建/修改你名下的文件；不加依赖；不碰契约文件本身；样式只用
既有令牌类；中英 copy 齐备；尊重 prefers-reduced-motion；指标必须带锚点、
无收据渲染诚实空态；完成后只跑
npx eslint <你的文件> 和（若有测试）npx vitest run <你的测试>，
不跑全局 type-check。若 eslint/编译仅因**并行包文件尚不存在**而报
import 未解析，这不算你的失败——记录到结果说明交给主代理在 P3 缝合。
结果说明里报告：完成了什么、自验收输出、对其他包的接缝诉求、你做过的
假设。失败两次就停。
```

```text
【W1】你的文件：src/frontend/components/library/FlipCard.tsx、
src/frontend/components/library/ResearchAssetCard.tsx。
实现设计文档 §4.3/§4.4/§4.6：FlipCard 为可复用客户端组件——点击/Enter/
Space 翻面（role="button"、tabIndex=0、aria-pressed），同组单卡翻面由
父级受控（受控 props 见 contracts.ts），hover 轻微 rotateY(6deg) 暗示，
翻面 300ms CSS 3D（backface-visibility:hidden + perspective），
reduced-motion 降级为 120ms 交叉淡化。ResearchAssetCard 渲染正面
（类型徽章/本地化名称/两行描述/元数据行）与背面（MetricStat 风格指标网格
+ 等宽锚点行带复制按钮 + DataSourceBadge + 既有路由行动链接 + 诚实空态）。
数字排版用 --font-data-mono；强调色只用 editorial-accent。
```

```text
【W2】你的文件：src/frontend/components/library/LibraryWorkbench.tsx、
src/frontend/app/library/page.tsx。
实现设计文档 §4.1/§4.2/§4.4/§4.5：page.tsx 服务端组件调用
lib/researchLibrary.ts 的装配函数取数（含 getCachedHealth 之类不需要，
保持最小），把装配结果传给 LibraryWorkbench（客户端）。Workbench 负责：
三分组（策略/因子/已验证候选）+ 组头计数、类型 chips 过滤、关键字搜索、
卡片/表格视图切换（表格用 TerminalTable，列排序客户端实现）、分组进场
staggered fade+up（一次性、总时长 ≤600ms）、ErrorBanner 透传 apiError、
整页与分组空态。卡片渲染引用 components/library 下 W1 的组件与
contracts.ts 契约（W1 并行施工中，按契约写 import 即可，不要自己实现
卡片）。页头用 PageHeader（eyebrow：研究资产/Research Assets）。
```

```text
【W3】你的文件：src/frontend/components/reports/ReportIssueCard.tsx、
src/frontend/components/reports/ReportsPeriodRail.tsx。
实现设计文档 §5.3/§5.4/§5.5：ReportIssueCard 渲染单期刊头卡——眉行
（类别徽章+period_key+日期范围）、衬线标题（--font-editorial-serif、
阅读列 --spacing-stream-max）、摘要（列表 snippet，展开态换 payload 的
main_storyline）、统计条（daily_count/event_count/period_change_pct，
null 显示 —，正负用 editorial-up/down）、主题手风琴（点击展开 synthesis
+ source_items 外链 rel="noreferrer"，200ms 高度过渡，可多开）、尾行
provenance 小字 + 「阅读全期」链接到 /brief/rollup/[publicId]、payload
校验失败或 warnings 非空时内联显示警告。展开取数由父级传入回调与数据
（契约见 contracts.ts），本组件不直接 fetch。ReportsPeriodRail 按
buildBriefRollupSidebarGroups 的分组语义渲染年/月期锚点列表 + 点击回调，
≥1280px 侧栏形态、窄屏下拉形态。
```

```text
【W4】你的文件：src/frontend/components/reports/ReportsStream.tsx、
src/frontend/app/reports/page.tsx。
实现设计文档 §5.1/§5.2/§5.5/§5.6：page.tsx 服务端首帧用
lib/reportsStream.ts 装配（weekly+monthly 各 12 条合并）。ReportsStream
（客户端）负责：sticky 分类标签（全部/周报/月报，客户端过滤）、滚动加载
哨兵（IntersectionObserver 触发 limit+24 重取合并去重，用 total 判断
还有没有更多，加载态与到底态可见）、单期展开时按需 getBriefRollup 拉
全文并缓存于 Map state、条目进场 fade+up 600ms 一次性、「回到最新」
浮动按钮（滚动超 2 屏出现）、整页与单类空态、ErrorBanner 透传。
条目渲染引用 components/reports 下 W3 的组件与 contracts.ts 契约
（W3 并行施工中，按契约 import，不要自己实现刊头卡）。期导航 rail 的
数据与滚动定位回调由你组装传入。
```

```text
【W5】你的文件：src/frontend/tests/e2e/library.spec.ts、
src/frontend/tests/e2e/reports.spec.ts，以及
src/frontend/tests/e2e/navigation-layout.spec.ts（只许加断言，禁止改动
或删除既有断言）。
参照既有 spec（如 brief-archive.spec.ts）的 fixture/helper 用法编写：
library.spec.ts——导航进入 /library、按 getByRole 找到卡片、点击翻面后
断言背面锚点元素可见、切换表格视图断言 TerminalTable 出现、类型过滤
生效；reports.spec.ts——导航进入 /reports、断言流条目渲染、点击周报/
月报标签断言过滤、展开一个主题手风琴断言 synthesis 文本出现、滚动到底
断言加载哨兵行为（或到底态文案）；navigation-layout.spec.ts——为两个
新导航项各加一条加法断言。所有选择器优先 getByRole/getByText，容忍
空档案：档案为空时断言诚实空态文案而不是硬编码数据。
```

## 8. 风险与对策

| 风险 | 对策 |
|---|---|
| 子代理越界改共享文件 | 所有权矩阵写进每条提示词；P3 主代理 `git diff --stat` 对照矩阵审计 |
| W1/W3 与 W2/W4 接缝 Prop 不齐 | W0 契约文件先行冻结；接缝修正只发生在 P3 主代理手里 |
| K3 过度动画/加依赖 | 提示词显式禁止清单 + P4 对照 §8 验收 |
| e2e 依赖本地栈 | 栈未跑则诚实记录跳过，不算失败；主人可后补 |
| 回测 metadata 键名与假设不符 | W0 先核对后编码，键名写进注释；对不上就停在 P1 报告 |
| swarm 限流挂起 | Kimi Code 原生 suspended/resume 机制，主代理等待即可 |

## 9. 验收与合并

- Kimi 终报 + `git log`/`git diff main --stat` 人工抽查后，由主人决定
  合并到 `main` 与是否让部署镜像 ff。本计划不授权 push 与部署。
- 合并后若要在常驻栈看效果：`bash scripts/local_mac_stack.sh start`
  会走生产 build（见平台 AGENTS.md），不需要额外操作。
