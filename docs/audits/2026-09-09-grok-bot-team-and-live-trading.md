# 「自动质检去仪式化」与 Grok Bot 投研团队/实盘接管可行性(2026-09-09)

范围:两件事——(A)主人要求去掉「闸门」一词及其带来的流程负担;(B)用 Grok Bot 订阅搭投研团队并评估接管实盘的可行性。调研:两路并行(Grok Bot 多 Bot 团队实操 / LLM 接管实盘的安全与证据),关键论断带 URL。本文件不产生任何代码或权限变更。

---

## A. 「闸门」问题:仪式归零、机器检查留下、改名

### A.1 先分清两类东西

现行链路里被统称为「闸门」的其实是两类:

1. **人工环节(真正的负担)**:研究作业要主人逐次授权;晋级因子库要人工 git diff+commit(Gate 3);live 三道人工确认;旧候选要在 /library 手动点 digest。
2. **机器自动检查(无人工负担)**:双引擎对账、DSR 多重检验惩罚、相关性去重 0.7、2× 成本、现金检查、DSL 白名单编译。这些全自动运行,主人从来不需要点任何东西——它们和 CI 里的测试是同性质的东西。

主人难受的来源是第 1 类的仪式感和第 2 类在报告里的措辞。处理办法不同。

### A.2 方案(建议)

- **改名**:仓内用户面(晨报/digest/报告/文档)不再出现「闸门」字样,统一称「自动质检」或「流水线环节」。词换了,功能不动。
- **人工环节批量化/取消**:
  - 研究授权:把逐次授权改为**常设批量预授权**(沿用 2026-08-21 digest 预授权模式):主人一句「本周假设卡过 schema+编译即自动入研究」即可,之后零点击;trials 账本照旧全记录,随时可撤。
  - 因子库晋级(原 Gate 3):改为**每月一次批量 review**;在批量窗口前,候选只进 paper $10k sleeve,不进库。
  - 机会/paper 层本来就没有人工步骤,维持。
- **机器检查必须留,这不是仪式**:三条硬证据——(a) FIDES:LLM 策略 40 个里 32 个自称跑赢、实际仅 1 个,没有执行层校验收到的全部是虚高声明;(b) Sharpe 35 的故意泄漏 oracle 能**通过** Deflated Sharpe 与 PBO——即统计检查本身都还不够,还要靠 DSL 白名单/双引擎这类结构防线;(c) Hou-Xue-Zhang:452 个已发表异象约 65% 严格复现失败。删掉这些检查,流水线产出的是「看起来盈利的随机数」。**可以调参(0.7 太严、DSR 0.95 太高都可以谈),不建议删测量。**
- **顺手清理**:hqa 侧 D-21 遗留三件套 `hqa/gate.py`、`hqa/holdout.py`、`hqa/trials.py` 是孤立死代码(只有 gate_cli 自引用),且与 Platform 现役 `research/trials.py` 语义重叠易混淆——建议直接删除,这才是真正能「处理掉」的闸门。

### A.3 不动的东西

live 资格的三道人工确认保留——理由见 B.3:那是真金白银,而且全行业(含已产品化的 Robinhood)都停在「人工确认+可即时断连」这个形态。

---

## B. Grok Bot 投研团队与实盘接管

### B.1 投研团队:可行,有先例,但注意成本与投递

**形态可行**:已有直接前例 hypergrok-trading-desk(7 Bot 交易台,GitHub 开源)与 AI Leverage 4-Bot 研究流水线(2026-09-01)。关键架构事实:
- 云电脑**每用户一台**(非每 Bot),所有 Bot 共享文件/登录态,官方明示不构成安全边界;
- 群聊 2-6 Bot 上限,群交接**只能纯文本**;bull/bear 辩论应做成单 Bot 内分段 prompt,不拆 Bot(省额度防刷屏);
- 独立 Risk Bot 必须(防 agent 附和);若涉执行,Execution Bot 必须独立且是唯一持钥者;
- 审批门要放在 Require Approval 规则层,不能放聊天里(「能读审批的 Bot 也能伪造审批」——hypergrok 原文教训)。

**建议配置(3-4 Bot 起步)**:Market Scout(盘中扫描,routine+TradingView 告警触发)、News/Research Analyst(X connector 只读扫 X+网页,内嵌多空辩论)、Risk Manager(独立一票否决)、Head of Desk(汇总日报落 /workspace)。

**成本实测警示**:周额度官方不公布,用户实测「10 分钟 Bot 活动≈40% 周额度」「重度使用不到 2 天烧光整周」;每日早报+晚报+扫描的团队推算月成本 **$500-1500(超额按 $2/$6 每 M token,无支出上限)**。控制手段:每任务开新会话、少挂 connector、浏览器 computer-use 能不用就不用、扫描合并成一个 routine。**重活(每日假设卡)留在 API cron($8-40/月),Grok Bot 团队只做人读的日报/辩论/机会清单。**

**产出投递(无官方 API/webhook)**:可用路径按推荐度——① Slack 插件发消息 / Gmail connector 发邮件(gmail.send 需启用,外发类挂 Require Approval);② 自建 MCP 通知桥(Telegram 桥模式已验证:~1 分钟延迟,约 60 分钟搭建);③ 零自建就是你和手机 App 推送直接看线程。X connector 只读不能发帖;无 Telegram 官方插件。Hermes→Grok 方向可用 Cursor webhook 唤醒 Bot(Bot 再经隧道读文件)。

**稳定性红线**:2026-08-25 全局卡死一周(08-25 至 09-01 恢复)——日报断了无所谓,**任何实盘相关链路不能以 Grok Bot 为单点**。

### B.2 实盘接管:三层结论(证据见 B.3)

**① 只读建议层——今天就能做。**
Grok 团队跑研究台(行情、资讯、多空辩论、早晚报),数据侧用**长桥官方 agent-auth**(2026 已上线:10 分钟一次性授权码、网页端预选权限范围、只勾「行情」、账户安全设置里随时可撤销)。这层风险≈普通 API 读权限,Hermes 侧 live_trading_enabled 保持 false,什么都不用改。

**② 确认执行层——满足前置条件后可小规模试。**
形态:「Grok/研究台出票 → 手机 Require Approval + Hermes 本地二次确认 → 本地 Hermes 经长桥 OpenAPI(短时效 agent-auth)下单 → 逐单对账」。前置条件(缺一不做):专用小额长桥账户(入金=可承受全损额度);只做长仓正股,禁融资融券/做空/期权交易;本地硬限额(单笔名义额/日额/价格偏离带/单数上限/标的白名单);独立 kill switch 与日亏熔断;通读 xAI 现行 ToS(本次抓取 403,未核验);接受富途协议 14.2 条款(凭证下的一切指示责任归你)。
参照系:Robinhood 2026-05-27 已把 agent 交易产品化,形态正是**隔离小账户+官方 MCP+每笔推送+人工确认可配+即时断连**——行业给出的答案就是这一层,不是全自主。
**坚决不做富途通道**:OpenD 是本机网关,经 funnel/ngrok 暴露公网=可被 CT 日志被动发现的裸服务(有实测统计:月增约 10 万个 .ts.net 域名,84% 无认证返回 200);把 OpenD RSA 私钥放进 Grok 共享云电脑=凭证进你控制不了的机器+命中富途设备锁/异地风控,双重否决。

**③ 全自主执行层——今天不该做。**
Grok Bot 持可交易凭证、无人逐单确认地跑实盘。四条独立证据链都指向同一结论(见 B.3)。X 上自称 7 天 87 倍的 Grok Bot 全自主 memecoin 台是反面教材:无审批、无风控、自营利益冲突、结果不可验证。

### B.3 为什么不建议全自主——证据汇总

- **能力面(真金实测)**:Prediction Arena(Kalshi 真金 57 天×$10k、6 个前沿模型)**全部亏损 -16.0%~-30.8%**;Alpha Arena(Hyperliquid 真金)GPT-5 累计最多 **-75%**,推理榜第一的模型是场上最差交易者——推理能力≠管钱能力。(arxiv.org/html/2604.07355v1;scienceshot.com 2026-08-25)
- **安全面(攻击面实测)**:间接 prompt injection 对工具型 agent 成功率 24-47%(InjecAgent,GPT-4 ReAct);Princeton/Sentient 对 ElizaOS 实证记忆注入+社媒操纵可让 agent 高位接盘,结论原文「prompt-based defenses are insufficient」;Freysa $47k 被注入骗走;ChatGPT Operator 被 GitHub issue 藏指令操控。Grok Bot 侧:共享云电脑非安全边界、审批不回滚已完成动作、Auto Review 是概率性模型判定(官方原文 "should complement, not replace, least privilege")。agent 会读到 X/网页/邮件——那全是潜在攻击载荷。
- **合规/账户面**:富途通用条款 5.9(账户应自行或经授权人士操作)+14.2(凭正确凭证的指示一律视为客户指示,**即使由未经授权第三方发出,责任全在客户**)+14.3(凭证唯一授权用户);moomoo ToS §8 明文禁止自动化装置访问;SFC 通函 25EC33(2025-06)要求券商把「云 IP 异地登录+新设备+交易模式突变」当账户盗用信号处理——Grok 云端登录几乎必中风控。Robinhood/eToro/Trading212 均有检测到非官方自动化即封号的政策(封号后 ACH 退款数周)。
- **行业面**:能把这件事产品化的 Robinhood 也只给「隔离账户+通知+可即时断连+无融资融券」;FINRA 2026 年报要求 novel supervision frameworks,SEC 券商 AI 指引预计 2026 Q3 才落地。监管框架未就位前,把主账户全权交给 beta 状态的云 agent,没有第二个参照物。

### B.4 建议的节奏

1. **本周**:Grok Bot 团队按 B.1 配置跑只读研究台(长桥 agent-auth 只勾行情;产出走 Slack/Gmail connector);每日假设卡仍走 API cron 进 Hermes。
2. **2-4 周**:观察团队产出质量与费用水位(设置心理月预算上限,无官方 cap 所以靠自查);Hermes 侧 paper 链路照常积累 DSR 账本。
3. **之后若仍想碰实盘**:新开长桥小额专用账户,按 B.2-② 前置清单逐项验收后,从单笔、当日可撤销的形态开始;全自主层维持不做,直到(a) 有第三方实验证明前沿模型能在你的品种上稳定盈利、(b) Grok Bot 出稳定版+支出上限+审批可回滚——目前三者全无。

## 主要来源

- Grok Bot 文档:docs.x.ai/grok-bot/*(faq、computer-and-apps、chat-and-collaboration、skills-routines-and-automations、approvals-security-and-privacy、teams-and-enterprises)
- 成本实测:cellcog.ai/blog/grok-bot-pricing(2026-08-14)、cellcog.ai/blog/grok-bot-cursor-pro(2026-08-27/09-08 更新)
- 团队先例:github.com/galleonlabs/hypergrok-trading-desk(v1.4.3);theaileverage.beehiiv.com(2026-09-01)
- 投递变通:grokbot.dev/use-cases/telegram-inbox-bridge(2026-08-21);Cursor forum 168199/168188
- 长桥 agent-auth:open.longbridge.com/zh-CN/docs/agent-auth;Futu OpenD 安全模型:openapi.futunn.com/futu-api-doc/opend/opend-cmd.html
- 券商条款:富途通用条款(foss-hk-sec PDF,~2025-06 版);moomoo ToS(2025-12-05);SFC 通函 25EC33(2025-06-06)
- Tailscale funnel 暴露面:attackresearch.com/post/private-until-it-isn-t(2026-02 数据)
- Robinhood Agentic:robinhood.com 支持页(2026-09-09 抓取);监管:awesomeagents.ai/news(2026-05-28)
- 实盘实验:Prediction Arena(arxiv.org/html/2604.07355v1);Alpha Arena(scienceshot.com 2026-08-25)
- 注入攻击:arxiv.org/abs/2403.02691(InjecAgent);eprint.iacr.org/2025/526;embracethered.com(2025-02-17);simonwillison.net(2024-11-29)
- 质检必要性:FIDES(arXiv:2608.23308);泄漏 oracle 过 DSR(arXiv:2608.27734);HMZX 复现(nber.org/papers/w23394)
- 未核验:xAI 2026 现行 ToS/AUP(403);Futu/moomoo 被 AI agent 浏览器下单实测(未找到);Grok Bot 专项 spend cap(不存在)。

## 局限

周额度具体数值官方未公布,成本估算基于用户自报样本;Grok Bot 处 beta,本评估有效期以月计;长桥 agent-auth 已上线但 OpenAPI 交易端点全集未逐页核实。
