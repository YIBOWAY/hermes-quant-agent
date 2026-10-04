# 浏览面升级设计：研究资产收据卡画廊 + 周报/月报阅读流

> **历史设计，不是现役 IA 或 NEXT。** 当前翻转卡实现在 `/collection`；`/library`
> 是候选库/显式挂仓动作面；`/reports` 未实现。下文同名路由方案不得继续施工。

- 日期：2026-08-18
- 状态：已批准范围（主人选定「只升级两个浏览面」），待实施
- 施工仓：`${HOME}/programs/ai-quant-platform`（平台仓，前端在 `src/frontend/`）
- 执行方式：Kimi K3 + Kimi Code CLI（swarm 模式），交接计划见
  `docs/superpowers/plans/2026-08-18-browse-surfaces-kimi-swarm.md`
- **本文档不是现行计划的一步。** HQA 现行计划是
  `docs/plans/2026-08-19-op-series-iteration.md`，两条线互不占道。

## 1. 背景与要解决的问题

系统的操作性（盯盘、复现、回测、模拟盘）已经立起来，但两类高价值内容仍以
工程工具形态呈现：

1. **研究资产**（策略/因子/已验证候选）散在策略目录工作台、因子实验室和
   `/hermes` 里，没有一个能一眼浏览「我有哪些资产、各自战绩如何」的入口。
2. **周报/月报**（brief rollup）数据与单期页面已存在
   （`/brief/rollup/[publicId]`，migration 033），但没有可以连续翻阅、
   按类别过滤的阅读面，只能从晨报侧栏逐期点。

主人参考了两个外部界面并确认了取舍：

- 参考一（健身工作室营销页）：取「卡片翻面显示深度信息」的交互。
- 参考二（瑜伽工作室长滚动页）：取「大留白、每屏一题、滚动渐显、行内
  展开、克制的强调色」的编辑部式阅读结构。**不取**它的浅暖配色（见 §9
  决策 D3）、打字机效果、音效、视差。

## 2. 目标 / 非目标

**目标**

- 新增 `/library`（研究资产库）：策略、因子、已验证候选的卡片画廊，
  卡片翻面显示**绑定收据锚点**的回测指标；与表格视图并存可切换。
- 新增 `/reports`（研究报刊）：周报/月报合并的编辑部式阅读流，
  滚动渐进加载 + 分类标签（全部/周报/月报）+ 期导航。
- 全部为**新增路由**，复用既有 API 与设计令牌，不动操作面。

**非目标（明确不做）**

- 不改桌面 `/desk`、值班 `/watch`、回测器 `/backtest`、策略目录
  `/strategies`、因子实验室 `/factor-lab`、`/brief` 与 `/hermes` 的现有行为。
- 不改后端（Python/FastAPI/SQL）任何代码；不加 offset 分页参数。
- 不新增 npm 依赖（动效用已有 `motion@^12` 或纯 CSS）。
- 不做浅色「纸感阅读主题」（记录为可复议项，见 D3）。
- 不引入任何 挂上/落地/成交 语义；本升级纯只读展示。

## 3. 设计原则（从参考页提炼，映射到家规）

1. **翻面 = 亮出证据**：正面是身份，背面是收据。每个指标必须与它的
   run/candidate 锚点同屏；没有收据就显示诚实空态。对应家规
   「无锚点的数字一律当未发生」「空账时说真话」。
2. **克制的动效**：渐显一次性触发（IntersectionObserver one-shot）、
   150–600ms、尊重 `prefers-reduced-motion`。禁止打字机、音效、视差、
   循环脉冲。参考二的教训：强调色只出现在少数几个地方。
3. **浏览不牺牲比较**：卡片画廊必须配等价的表格视图（对比模式），
   一键切换；翻面用点击（可钉住、可键盘），hover 只做轻微提示。
4. **样本与真实分离**：沿用 `DataSourceBadge` / `isSampleSource` 语义，
   sample 来源的指标必须带 SAMPLE 徽章。
5. **数字不加修辞**：指标排版用 `--font-data-mono`，不放大、不加光效；
   任何页面不得出现投资建议式措辞（平台 AGENTS.md「Do Not」）。

## 4. Feature A：`/library` 研究资产库

### 4.1 路由与导航

- 新路由 `app/library/page.tsx`（服务端组件）+ 客户端画廊组件。
- `lib/navConfig.ts` 新增导航项 `{ id: "library", href: "/library" }`，
  图标建议 `LayersIcon`/`Grid3x3`（lucide 已有）。`lib/navConfig.test.ts`
  与 `tests/e2e/navigation-layout.spec.ts` **只做加法**更新。
- 中英文案：`研究资产库` / `Research Library`（沿用组件内
  `copy = { en, zh }` 模式 + `getServerLocale`）。

### 4.2 数据契约（全部为既有端点，禁止发明）

| 数据 | 来源函数（`lib/api.ts` / `lib/briefRollup.ts`） | 用途 |
|---|---|---|
| 策略元数据 | `getStrategies()` → `StrategyMetadata[]`（id, name, display_name_zh, description, paper_source） | 策略卡正面 |
| 因子元数据 | `getFactors()` → `FactorMetadata[]`（factor_id, factor_name, display_name_zh, factor_version, lookback, direction, description） | 因子卡正面 |
| 回测列表 | `getBacktests()` → `BacktestSummary[]`（id, source, metrics{total_return, sharpe, max_drawdown}） | 卡背指标候选池 |
| 回测详情 | `getBacktestDetail(runId)` → metadata（含 strategy_id / factor_ids） | 回测↔资产关联 |
| 已验证候选 | `getAgentCandidates()` / `getAgentCandidateDetail(id)` | 候选卡（含 digest、状态） |

**关联规则（新建 `lib/researchLibrary.ts`，纯函数 + vitest 覆盖）：**

1. 取 `getBacktests()` 前 `LIBRARY_BACKTEST_SCAN_LIMIT = 24` 条，服务端
   并发 `getBacktestDetail` 拿 metadata。
2. **实施前必须先核对真实 metadata 键名**：读
   `src/quant_system/backtest/pipeline.py` 的持久化路径，或 curl 一条真实
   run（`/api/backtests` → `/api/backtests/{id}`），确认 `strategy_id`、
   `factor_ids` 在 metadata 中的确切键位。**禁止凭猜测写映射。**
3. 每个策略/因子取「扫描窗口内最新一条关联回测」为卡背数据：
   `sharpe`、`max_drawdown`、`total_return` + `run_id` + `source`。
4. 扫描窗口内无关联回测 → 卡背显示诚实空态（§4.5）。窗口是产品语义的
   一部分，背面固定注明「最近 24 条回测内」，中英同义。

### 4.3 卡片信息架构

三个分组，组头带计数：`策略` / `因子` / `已验证候选`。

**正面（身份）**

- 类型徽章（策略/因子/候选）+ 本地化名称（zh 优先 `display_name_zh`）
- 一行描述（`line-clamp-2`）
- 元数据行：因子卡显示 `direction · lookback · version`；策略卡显示
  `paper_source`（论文出处）；候选卡显示状态字段与创建时间
- 右下角翻面提示图标（点击翻面）

**背面（收据）**

- 指标网格（`MetricStat` 风格、`--font-data-mono`）：Sharpe、最大回撤、
  总收益（候选卡显示其 API 提供的验证字段与引擎信息）
- 锚点行：`run_id` / `candidate digest` 等宽字体 + 复制按钮
- `DataSourceBadge`（sample 来源必须可见）
- 行动链接：策略卡 →「在目录中打开」`/strategies`、「打开回测器」
  `/backtest`；因子卡 →「打开因子实验室」`/factor-lab`；候选卡 →
  「在 Hermes 查看」`/hermes` 下的既有候选详情入口。链接只用现存路由；
  查询参数（如预选某策略/因子）**必须先核对目标页面 searchParams 的
  实际支持再使用，禁止发明参数**。

### 4.4 交互规格

- **点击/回车/空格翻面**，卡片是 `role="button"`、`tabIndex=0`、
  `aria-pressed` 表达翻面态；再次点击翻回。一次只允许一张卡处于翻面态
  （点击新卡自动翻回旧卡），保证画面可扫视。
- hover：轻微 `rotateY(6deg)` + 阴影提升作为「可翻」暗示；不自动翻面。
- 翻面动画：CSS `transform: rotateY(180deg)` + `backface-visibility:
  hidden` + `perspective`，300ms ease；`prefers-reduced-motion` 时改为
  120ms 交叉淡入淡出（无 3D）。
- 进场：分组内卡片一次性 staggered fade+up（每张延迟 ≤40ms，总时长
  ≤600ms）；reduced-motion 时直接显示。
- 视图切换：右上 `卡片 / 表格` 切换（`TerminalToolbarButton` 风格），
  表格视图用既有 `TerminalTable` 呈现同一数据集（名称、类型、Sharpe、
  回撤、总收益、锚点、来源徽章），支持列排序（客户端）。
- 过滤与搜索：类型 chips（全部/策略/因子/候选）+ 关键字搜索
  （匹配名称与描述，客户端过滤）。

### 4.5 空态与诚实规则

- 无关联回测的卡背：标题「无已验证回测收据」/ "No verified backtest
  receipt"，正文一句话说明扫描窗口，附「去回测」链接。禁止显示占位数字。
- 候选索引为空：组内空态说明「已验证候选由双引擎研究作业产出」，不虚构。
- 任一 API `apiError` → 沿用 `ErrorBanner` 顶部呈现，卡片区照常渲染
  其余可用数据。
- 指标为 `undefined`/`null` → 显示 `—`，不显示 0。

### 4.6 视觉规格

- 全部使用 QUANTUM_CORE 令牌（`app/globals.css` 是唯一事实源）：
  卡正面 `bg-bg-surface`、卡背 `bg-bg-surface-muted`、边框
  `border-border-subtle`、圆角 `--radius-card`。
- 强调色只用 `--color-editorial-accent`（#6cb2ff），且只出现在：类型徽章、
  翻面提示图标、行动链接 hover。状态语义色沿用 success/danger/warning。
- 组头用 `SectionTitle`；页头用 `PageHeader`（eyebrow：`研究资产` /
  `Research Assets`）。

## 5. Feature B：`/reports` 研究报刊阅读流

### 5.1 路由与导航

- 新路由 `app/reports/page.tsx`（服务端首帧）+ 客户端流组件。
- `lib/navConfig.ts` 新增 `{ id: "reports", href: "/reports" }`。
- 文案：`研究报刊` / `Reports`。

### 5.2 数据契约

- `listBriefRollups(kind, locale, limit)`（`lib/briefRollup.ts`）分别取
  `weekly` 与 `monthly`，按 `period_start` 降序合并为单一流。
- 列表端点只支持 `limit`（`/api/brief/rollups?kind=&locale=&limit=`，
  已核对后端 `routes/brief.py`）。**渐进加载策略**：首屏各取 12，滚动
  哨兵触发时 limit 递增 +24 重取并去重合并；`total` 字段判断是否还有更多。
  本地档案量级（周报 ≤52/年、月报 12/年）下该策略成本可忽略；
  offset 参数属后端改动，明确不做。
- 展开单期主题时用列表项已有字段（title/snippet）+ 按需
  `getBriefRollup(publicId)` 拉全文 payload（topics、stats、
  main_storyline、provenance），`normalizeBriefRollupEnvelope` 校验，
  客户端缓存于组件 state（Map by publicId），不重复拉取。

### 5.3 流条目结构（每期一张「刊头卡」）

- 眉行：类别徽章（周报/月报）+ `period_key`（如 `2026-W33` / `2026-07`）
  + 期间日期范围。
- 标题：`--font-editorial-serif` 衬线，列宽 `--spacing-stream-max`
  （720px）阅读列，居中于 `--spacing-editorial-column` 容器。
- 摘要：列表 `snippet`；展开后替换为 `main_storyline` 全文。
- 统计条（等宽字体，横排小字）：`daily_count` 篇日报 ·
  `event_count` 事件 · `period_change_pct`（若为 null 显示 `—`；
  正负用 editorial-up/down 色）。数字来自归档 payload，本身即收据。
- **主题手风琴**（参考二「日程行展开」模式）：每个 topic 一行，点击
  展开 synthesis 全文 + `source_items` 来源链接列表（外链
  `rel="noreferrer"`）。同一时刻允许多行展开。
- 尾行：出处（`provenance.model`、`generated_at`）小字 +
  「阅读全期」链接 → 既有 `/brief/rollup/[publicId]`（保留深链家规）。
- 单期 payload 校验失败或 `warnings` 非空 → 条目内联显示既有警告文案，
  不隐藏。

### 5.4 分类与期导航

- 顶部 sticky 标签：`全部 / 周报 / 月报`（客户端过滤已加载条目，
  切换不重置滚动位置到顶部以外的状态）。
- 右侧 rail（≥1280px 显示，窄屏折叠为顶部下拉）：按年分组的期锚点
  列表（周报按月分组，复用 `buildBriefRollupSidebarGroups` 的分组语义），
  点击滚动到对应条目（若未加载则先加载到该期再滚动——实现允许
  简化为「加载全部再滚动」，量级允许）。
- 「回到最新」浮动按钮：滚动超过 2 屏后出现。

### 5.5 动效边界

- 条目进场 fade+up 600ms 一次性；手风琴展开 200ms 高度过渡；
  全部尊重 `prefers-reduced-motion`。
- 明确禁止：打字机、音效、视差、Ken Burns、自动轮播。

### 5.6 空态

- 两类都为空：整页空态说明「周报/月报由既有 rollup 管道按期生成，
  当前档案为空」；单类为空：该标签下显示同款小空态。禁止示例假数据。

## 6. 共享工程契约

**新增文件（其余文件不动，除 §4.1/§5.1 列出的导航三件套）**

```text
src/frontend/lib/researchLibrary.ts          # 画廊数据装配（纯函数）
src/frontend/lib/researchLibrary.test.ts     # vitest
src/frontend/lib/reportsStream.ts            # 流合并/去重/分组（纯函数）
src/frontend/lib/reportsStream.test.ts       # vitest
src/frontend/components/library/contracts.ts # 画廊组件 Prop 契约（并行施工前冻结）
src/frontend/components/reports/contracts.ts # 报刊组件 Prop 契约（并行施工前冻结）
src/frontend/app/library/page.tsx
src/frontend/components/library/FlipCard.tsx           # 可复用翻面容器
src/frontend/components/library/ResearchAssetCard.tsx  # 正/背面内容
src/frontend/components/library/LibraryWorkbench.tsx   # 画廊+表格+过滤
src/frontend/app/reports/page.tsx
src/frontend/components/reports/ReportsStream.tsx      # 流+加载哨兵+标签
src/frontend/components/reports/ReportIssueCard.tsx    # 刊头卡+主题手风琴
src/frontend/components/reports/ReportsPeriodRail.tsx  # 期导航
src/frontend/tests/e2e/library.spec.ts
src/frontend/tests/e2e/reports.spec.ts
```

- 服务端组件负责取数首帧，客户端组件只做交互（翻面、滚动加载、标签、
  手风琴）。同源读一律走 `lib/api.ts` / `lib/briefRollup.ts` 既有函数。
- i18n：每个组件内 `copy = { en, zh }`；路由经 `localizePath`。
- 不新增依赖；动效优先纯 CSS，需要编排时用已有 `motion` 包。
- TypeScript strict 通过 `npm run type-check`；不改
  `lib/api.generated.ts`（生成物）。

## 7. 测试与验收

- vitest：`researchLibrary`（回测→资产映射、窗口截断、空态分支、
  sample 标记透传）、`reportsStream`（合并排序、limit 递增去重、
  分组、过滤）。
- Playwright（`library.spec.ts` / `reports.spec.ts`）：导航可达、
  卡片点击翻面并显示锚点、视图切换到表格、reports 标签过滤、
  主题手风琴展开、滚动加载哨兵触发。选择器优先 `getByRole`。
- `navigation-layout.spec.ts` 与 `navConfig.test.ts` 只做**加法**断言。
- 全绿命令（平台仓）：
  `npm --prefix src/frontend run type-check && npm --prefix src/frontend run lint && npm --prefix src/frontend run test && npm --prefix src/frontend run build`
- e2e 依赖本地栈；栈未运行时按平台 AGENTS.md「Definition of Done」
  诚实报告跳过项。

## 8. 验收清单（对照主人最初诉求）

- [ ] 策略/因子卡片鼠标悬停有翻面暗示、点击翻面看到夏普/回撤等指标
- [ ] 每个指标旁有 run/digest 锚点与来源徽章，无收据显示诚实空态
- [ ] 卡片/表格一键切换，表格可排序比较
- [ ] 周报/月报单流无限下翻、滚动渐显、可按周报/月报分类
- [ ] 期导航可跳转到任意一期，深链仍指向既有单期页
- [ ] 操作面路由零 diff；`live_trading_enabled` 等安全语义零涉及

## 9. 决策记录

- **D1 翻面用点击而非 hover**：可钉住、可键盘、可截图；hover 只做暗示。
- **D2 画廊与表格并存**：浏览要愉悦，比较要高效，二者不互斥。
- **D3 保持 QUANTUM_CORE 暗色编辑部，不做浅色纸感主题**：参考二的价值
  取其结构与克制而非配色；避免品牌分裂与双倍视觉 QA。若日后重开，
  实现路径是 `/reports` 作用域内 `[data-reading-theme]` 令牌替换，
  约一天工作量。
- **D4 渐进 limit 而非 offset 分页**：后端只支持 limit；本地档案量级下
  重取成本可忽略；不为美学改后端。
- **D5 新路由而非改造 `/strategies`、`/brief`**：既有页面标题/按钮被
  e2e 契约断言，swarm 并行施工需要不相交的文件所有权；新增路由 +
  深链回既有页是最小风险路径。
- **D6 候选卡进画廊但只读**：`/hermes` 仍是候选的操作面；画廊只展示
  与深链，不承载 review/approve 动作。
