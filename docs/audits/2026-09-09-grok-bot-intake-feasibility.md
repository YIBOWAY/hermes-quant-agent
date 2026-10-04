# Grok Bot「每日因子发现助手」设想可行性评估(2026-09-09)

问题:xAI 新发布的 Grok Bot 能否作为外部发现助手,每天自动挖掘因子/策略、发回 Mac 本地、进入 HQA 管道自动回测验证,甚至自动组合多因子策略?
调研方式:两路并行调研(Grok Bot 产品正身与能力 / xAI API 与投递集成路径),官方文档(docs.x.ai、x.ai/news)优先,关键论断带 URL 与日期;未核实的明确标注。
本评估不改动任何产品代码、Gate 与权限设置。

---

## 0. 结论

**设想方向正确、可行,但载体不该是消费级 Grok Bot,而应是「本地 launchd cron + xAI API(grok-4.6,json_schema 结构化输出)+ 直接写盘」。** Grok Bot(2026-08-11 beta 的常驻云电脑产品)的输出只能进对话线程,没有 webhook/邮件/API 投递,且 beta 稳定性差、费用无上限不透明;而 API 路线确定性最高、投递层直接消失、成本约 **$8-40/月**,基础设施你已有(RD-Agent 现用 `openai/grok-4.6` 经 LiteLLM 风格后端)。

Grok 相对你现有管道**唯一的增量价值是 x_search**:原生 X 语义搜索——恰好把上一轮调研判死的「X 渠道」(免费 API 已死、Nitter 关停)以按量计费方式救回来。其余能力(arXiv/博客/RSS/Reddit)免费 RSS 即可,不需要任何 bot。

三个必须先立住的纪律(有硬实证支撑,见 §3):
1. **LLM 自评数字一律不信**——FIDES:LLM 策略 32/40 声称跑赢 buy-and-hold,实际仅 1 个;裁判模型换掉会让 >50% 结论翻转。评估只走本地执行引擎。
2. **统计修正不替代结构防泄漏**——Sharpe 35 的故意泄漏 oracle 能通过 Deflated Sharpe 与 PBO。你的白名单 DSL + 编译校验 + 双引擎对账正是结构性防线,保持。
3. **保留「假设卡 + 主人 digest 授权」环节**——论文实证:预注册假设的证据门槛本应低于暴力搜索;且仓内红线「没有授权禁止发明研究作业」与 8/21 digest 预授权模式不变。全自动化到「闸门+paper」为止,live 永远不出自动链。

---

## 1. Grok Bot 产品事实(xAI,2026-08-11 beta)

官方定义(docs.x.ai release notes):“Durable AI teammates that work on a persistent cloud computer, with messaging, approvals, connectors, and routines.” 每个 Bot 一台持久云端电脑(浏览器+终端+文件系统),与 Cursor 订阅体系深度互锁。

- **能做**:自然语言日程 routines(“Every weekday 8:00 AM …”),云端 24/7 执行、本机可关;Bring Your Own MCP(须公网可达,拒绝 localhost);X connector 只读(search posts/timeline/mentions,2026-08-29 公告);研究型 daily digest 正是官方用例形态。
- **不能做(对本设想致命)**:输出只进对话线程;webhook/邮件/API 回调/结构化 JSON 投递——文档零承诺;/workspace 文件取回路径不明。
- **可靠性**:2026-08-20/21 全局卡死事故(多用户所有 Bot 同失效,Cursor 员工确认);token 消耗大(实测 day-one 烧 42% 周额度);**独立周额度制、超额按 raw token 计费、无支出上限、无公开配额**;无 SOC 2/ISO 合规声明;test run 无沙箱、审批不回滚已完成动作。
- **定价**:不单独卖,含在 SuperGrok(~$30/mo)/Heavy($300/mo)/Cursor Pro($20)/Ultra($200)等档。
- **真金交易实证**:Prediction Arena(6 模型各 $10,000 自主交易 57 天):Kalshi -16%~-30.8%、Polymarket ~-1.1% 全亏;病毒传播的“68.4% 胜率”PDF 被证实伪造截图。(whales.market 2026-09-07 转述)

来源:x.ai/news/grok-bot-more-plans、docs.x.ai/grok-bot/*、cellcog.ai/blog/grok-bot-problems(2026-08-23)、eesel.ai/blog/grok-bot-review、blotato.com/blog/grok-bot-x-connector。

## 2. xAI API 事实(docs.x.ai,2026-09 快照)

- 模型:grok-4.6(500k ctx,**$2/$6 每百万 token** <200k 提示,≥200k 翻倍 $4/$12;知识截止 2026-02-01);grok-4.3(1M ctx)$1.25/$2.5;Batch API 8 折。与 OpenAI SDK/Responses API 兼容——**你现有 RD-Agent 的 `openai/grok-4.6` 调法直接可用**。
- Agentic tools:`web_search` $5/1k 次;`x_search` 现 $5/1k 次,**2026-09-21 起改 $5/1k posts + $10/1k profiles**(每条返回 post 计费,含父帖/引用;可用 allowed_x_handles≤20 + from/to_date 控制量);`code_execution` $5/1k。
- **Structured output:response_format=json_schema 有 schema 保证**(Draft 2020-12),支持 pattern(ECMA-262 子集)、min/maxItems 等——可把 DSL 白名单直接编码进 schema。
- 速率:T0($0 累计消费)即 150 RPS / 50M TPM——单人每日任务无瓶颈。
- **API 侧没有托管定时任务**(Grok Automations 是消费者功能,投递仅邮件+App 推送;Grok Build /loop 是 CLI 本地功能、7 天过期)。自建 cron 不可避免——而这恰好消除了投递层。

对照:X 官方 API 也读得到 post($0.005/条,与 x_search 新价同单位),但没有语义搜索+多模态理解的打包;且 x_search 与生成模型同会话,一次调用完成「搜 X→提炼假设」。

## 3. LLM 生成因子的质量控制实证(本轮增量)

- **FIDES**(arXiv:2608.23308,2026-08-24):say/do/result 三视图对账 + 沙箱 lag-one OOS 回测;**40 个 LLM 策略 32 个声称跑赢 buy-and-hold,实际仅 1 个**;LLM 裁判换模型 >50% 结论翻转;探针式前视检测会漏 Close.shift(-1) 注入。
- **What survives honest evaluation?**(arXiv:2608.27734,2026-08-27):**Sharpe 35 的故意泄漏 oracle 能通过 Deflated Sharpe 与 PBO**——DSR/PBO 不足以捕捉结构性泄漏,必须在特征构造层面排除(白名单 DSL+AST 校验);两个前沿模型、100 候选预算下,诚实评估拒绝全部 LLM 策略;**预注册假设的证据门槛应低于暴力搜索**——直接支持「假设卡+人工授权」设计。
- **AlphaForgeBench**(arXiv:2602.18481,KDD 2026):LLM 直接下单不稳定,**改为生成可执行代码后 6 模型回测通过率 >96%**、温度不变——「LLM 产 DSL/代码 + 确定性引擎评分」可行且可复现。
- **Hubble**(arXiv:2604.09601):受限 DSL + AST 沙箱 + 结构化错误回传迭代 → **100% 计算稳定性**(181 个语法有效因子零执行失败)——正是该抄的模式:格式校验 + 编译失败诊断回传,1-2 轮自我修复。
- 前科:zl3311/alpha-mining(LLM+BRAIN 在线回测管道,已归档,**BRAIN 账号被封**,repo 含 POSTMORTEM);ZXTLQQ/FactorGPT(LangGraph 闭环+子进程沙箱+白名单 import+AST 前视检测,MIT,活跃早期,可借鉴)。

## 4. 云端 → Mac 的投递模式

关键洞察:**若「云端」只是调 API,最简架构是本地 cron 直调 API、结果当场写盘,投递层整个消失。** 只有用托管产品(Claude routines/Deep Research/Automations)才需要投递。托管路径对照:git push+本地 pull 最可靠(版本化天然审计,Claude Code routines 原生支持);Tailscale Funnel(免费,固定 ts.net 域名,Mac 无需公网 IP)或 ngrok(免费 1GB/月)接 webhook,坑是 Mac 睡眠即断;邮件解析只配兜底;iCloud/Dropbox 共享文件夹**不推荐**(占位文件/幻影文件/协调 API 绕过,cabeen.io 2026-01-15)。

## 5. 与 HQA 权限模型的适配(红线核对)

- 仓内红线:「没有授权禁止发明研究作业/观察周期」;同一 operation 恰好 1 job;新研究全过后自动挂 $10,000 sleeve;live 永远三道人闸;hang_if_pass 已永久删除。
- 适配设计:**Grok 产出物一律是「假设卡」(intake 材料),不是研究作业。** 假设卡进入只读 append-only intake 账本 + 晨报展示;由主人在 chat/library 发起 **digest 绑定的一次性预授权**把选中的卡转成 chat-research 请求(与 2026-08-21 request 级预授权裁决同构)。从授权点开始,现有全链路(enqueue→双引擎→DSR/corr/成本→自动 sleeve)原样复用,无需新权限。
- 「每天发现→自动回测」的最后一步因此是合规的:自动化的只是卡的生产与展示;作业授权仍是主人的一个 digest 动作(可批量)。
- 「自动组合成多因子策略」属于**二期**:ML 训练未进准入链路是已确认缺口(Qlib DatasetH/Ridge 现在只是只读评价件);组合增量测试(原因子集 vs +新因子,相同条件下成本后收益/回撤/分散)需要先建「增量价值」评估入口。先跑通单因子卡管线,再谈组合层。

## 6. 推荐架构(P1 工程设计)

```
[免费源: arXiv q-fin RSS / 博客 RSS / Reddit 周榜]  ─┐
[xAI x_search: 限量 handles+日期窗, X 语义信号]      ─┼─> 素材包(本地组装,确定格式)
[OSAP/JKP 参考面板 + 已挂因子清单 + 近期失败卡片]     ─┘
        │
        ▼  (本地 launchd cron, 每交易日 07:30)
grok-4.6 API 调用
  system prompt = DSL 白名单规范 + 假设卡撰写规范 + 「只做机制驱动假设,禁止编造论文」
  response_format = json_schema(卡字段硬约束; formula 字段限 DSL 语法 pattern)
  tools = web_search / x_search(限量)
        │
        ▼  本地校验(全部确定性,无 LLM)
schema 校验 → compile_qlib_expr 白名单编译(失败带诊断回传重试 ≤2 次,Hubble 模式)
→ 去重(对 registry 与在册因子做相似度) → append-only 写盘 data/intake/cards/<date>.jsonl
(digest 绑定、sha256 身份、含 source_urls 与 prompt 版本回执)
        │
        ▼
晨报展示「今日 N 张假设卡」(premarket_digest 扩展位)
        │
        ▼  主人 digest 预授权(可批量)
选中卡 → chat-research 请求(note/formula/universe 直接来自卡) → 现有双引擎+DSR 闸门
→ 全过自动挂 $10k sleeve(现状)→ trials ledger 记 source=grok-intake 标签
        │
        ▼  反馈闭环
周度统计:各渠道假设卡的闸门通过率/衰减速度 → 反哺 prompt 与渠道权重
```

**成本估算**(每日 5-10 卡 + 周度组合建议,30 天):token 费 ~$7/月(grok-4.6,输入 0.9M+输出 0.75M);web_search ~$0.45/月;x_search 现价 ~$0.3/月,**9/21 后按每次 50-100 posts 限量为 ~$15-30/月**;合计 **$8-40/月**。周度组合建议若挂 o4-mini-deep-research 再加 $4-12/月。

**x_search 提示**:它是这条链唯一的付费变量;用 allowed_x_handles(≤20 个高信噪账号)+ 硬日期窗控量;X 内容只当线索源头,卡必须给出可独立核实的机制与外部出处,否则打回。

## 7. 替代方案对照

| 方案 | 确定性 | 投递 | X 数据 | 成本/月 | 工程量 | 结论 |
|---|---|---|---|---|---|---|
| Grok Bot 消费产品 | 低(自由文本对话) | 仅对话线程 | 只读 connector | $20-300+ 超额无上限 | 低但取数难 | **否** |
| Grok Automations/ChatGPT Tasks | 低 | 仅邮件/推送 | Grok 有 | $10-30 | 低,解析器是持续负担 | 否(兜底可用) |
| **xAI API + 本地 cron** | **高(json_schema 保证,temp 0)** | **无投递层,直写盘** | **强(x_search 独家打包)** | **$8-40** | 中(1 launchd+prompt+schema+校验器) | **推荐** |
| Claude Code routines(云端定时+git push→本地 pull) | 中高 | 高(git) | 无 | $20-100 订阅 | 低-中 | 可选对照 |
| OpenAI/Perplexity API 自建 | 高 | 无投递层 | 无 | $5-30(+DR $4-60) | 中 | 可互换 |

## 8. 风险与未决

1. **提案质量风险(最大)**:仓内 2026-09-07 实测 RD-Agent 冻结 3 条公式全部跑输同池等权——冷启动自由生成 precision 不足。对策:prompt 强制「机制分类先行(事件/风险溢价/行为/结构)→ 假设卡 → DSL 公式」两步走,并用 intake 的论文/博客素材当种子;把首月指标定为「卡的闸门通过率」而非因子数量。
2. x_search 9/21 计费变更:上量前先跑一周小样本核算每条 post 成本。
3. Grok 模型幻觉:所有卡必须附 source_urls 且本地可点开核实;FIDES 证据下禁止任何「模型自评收益」字段进卡(API 层面 schema 就不留这个字段)。
4. 泄露防线:DSL 白名单编译 + 双引擎对账是结构防线;DSR/PBO 不能单独依赖(Sharpe-35 oracle 教训)。
5. 未核实项:grok.com/plans 官方价(403)、xAI 无免费 credits 的官方明示、Grok Bot routine 是否 7 天过期、「LLM→本地投递」专用开源项目(未找到)。

## 9. 对设想的最终裁决

- **可行**:技术上今天就能搭(你已有 API 通道、cron 体系、JSON 入口、闸门),月成本一杯咖啡到一顿外卖之间。
- **修正三点**:载体用 API 不用 Grok Bot 消费产品;评估只信本地引擎、LLM 自评字段 schema 层禁入;自动化止于「主人 digest 授权 → 闸门 → paper」,组合多因子属二期。
- **期望管理**:这条链的价值是「结构化、机制锚定、本地可验的假设流量」,不是「自动产出盈利因子」;产出品的平均质量先按 RD-Agent 那 3 条的实测水位预期,靠闸门与衰减监控决定去留。
