# 2026-09-01 Binge 改动审计（K3，独立审计员）

审计窗口：2026-08-30 凌晨 ～ 2026-08-31 深夜，Grok / Codex / "Claude 壳（实为 grok-4.5 + glm-5.3）" 三方交叉操作。
取证方式：12 路并行只读取证（git 全量、关键 diff 逐 hunk、三份会话日志原话、部署镜像本地只读状态）。产品代码零改动。

## 1. TLDR（≤10 行）

1. **没有 kill 级改动。** 全部 20 项已提交改动 + 52 文件未提交批，逐项对照产品合同后均为 (a) 合同修补或 (b) 有测试的合理 fail-closed；未发现 (c) 闸门膨胀——Codex 的「不加权限门/硬隔离/护栏」禁令被实际遵守（diff 全量 grep：`live_trading`/`kill_switch`/`hang`/`push`/`paper_cycle`/DSR 0.95/去重 0.7/1bp+5bp 零越界）。
2. **真正落地的**：HQA 4 提交（OSS-GUARD-1 技能纪律、session_structure 只读计算器×2、PIT 文档）；Platform 16 提交（UI 丝滑 3 片 + brief/Hermes 修复 + stack/connector 启动竞态修复 + 回测 PIT 身份修复）。
3. **还 dirty 的**：HQA 52 文件 +1516/−149 的 Codex 全仓审查修复批——内容合格，但**未提交且已事实上线**（cron wrapper 直接跑 source，doctor/watchdog 已用未提交代码跑过）。这是最大风险。
4. **最大风险不是代码，是状态**：未提交即在线 + 全局 git 钩子 `ponytail-hooks`（binge 期安装）拦截所有仓库 commit 挂起 >120s，收口提交会被它卡住。
5. **部署镜像**：仅落后 Platform main 恰好 1 个提交（`6e1c087` PIT，计划已声明「未部署」，自洽）；但镜像内有 2 个 dirty 数据文件，会挡住未来 ff。
6. **结论：不是 freeze，也不是回滚——恰好做一片：HQA-WIP-CLOSEOUT-1（收口提交 52 文件批）**。见 §5。
7. 外部仓调研（QuantMind/quant-buddy/Indicator Go/Zero Sum/price-action）全部保持树外，已核实零引入。
8. 会话归因修正：`cbf7d707` 虽在 Claude harness 下，实际模型是 grok-4.5/glm-5.3；HQA 4 提交与 dirty 批出自 Codex（Grok 写 prompt），Platform UI 片出自「Claude 壳」+ Codex subagent。

## 2. 清单表

### 2.1 HQA 已提交（main，领先 origin 111）

| id | 仓 | 状态 | sha/路径 | 是什么 | 判定 | 理由 | 证据 |
|---|---|---|---|---|---|---|---|
| C1 | HQA | committed | `4006899` | OSS-GUARD-1：技能卡加「无具名 artifact 不得编造 GEX/墙/VWAP/BOS 等」纪律 + 安装测试锁死 | **keep** | (a) 合同修补；主人经 Codex /goal 明文授权（附件 5661 字），非擅自加门 | `skills/hermes/hqa-quant/SKILL.md:28-38`；`tests/test_install.py:1724-1748`；Codex rollout 01a05439 03:51:05 |
| C2 | HQA | committed | `e8e33eb` | STRUCT-ARTIFACT-1：`hqa/session_structure.py` 只读 VWAP/session 计算器，`proposal_only=true`、`trading_allowed=false`，8 个越界字段恒 unavailable | **keep** | (b)；fail-closed 是 goal 明文规格；全仓无生产调用方（孤儿），零风险 | `hqa/session_structure.py:20-29,212-224`；`tests/test_session_structure.py`（20 绿） |
| C3 | HQA | committed | `5147fb4` | STRUCT-CONTRACT-2：full-session scope、跨日 bars fail-closed | **keep** | 同片正确性修正；主人 05:28 批准清单第 4 项 | `hqa/session_structure.py:212-260` |
| C4 | HQA | committed | `c3d8101` | PIT-IDENTITY-1 文档记录 + 旧审计归因修正 | **keep** | 纯文档事实校准 | `docs/README.md:39,117-121` |

### 2.2 HQA 未提交批（52 文件 +1516/−149，按主题归 7 组）

| id | 状态 | 路径 | 是什么 | 判定 | 理由 | 证据 |
|---|---|---|---|---|---|---|
| D1 | dirty | `hqa/hermes_update.py`、`tests/test_hermes_update.py`(+257) | 受控更新器 7 项加固：stderr 打 digest 不回显、merge/ff 钉死 resolved SHA 消除 TOCTOU、validation 不得改候选源码、回滚改 `reset --keep` 先核 HEAD、receipt 先于清理、rollback 失败写实 HEAD | **keep** | 7/7 有测试（16/16 现场跑绿）；唯一的「新门」只拦更新器自建候选，不拦用户 | `hqa/hermes_update.py:102-111,332-339,467,496-503,528,551-623,625-652,727-780` |
| D2 | dirty | `scripts/install.sh:12-27`、`scripts/complete_hqa_gate.py:99-106`、`scripts/verify_rehearsal_review.py:144-151`、`native/intent-payload-crypto/main.swift:89-94` | install 路径注入闸（补未加引号模板替换的真洞）；两处 `1e309`/孤代理异常 typed 化；Swift helper 拒绝反斜杠防 `\u006fperation` 转义键别名 | **keep** | (a)+(b)；每个洞都有复现型测试；白名单不挡真实路径 | `tests/test_install.py:306-371`、`test_intent_payload_crypto.py:274-280`（真编译 helper） |
| D3 | dirty | `hqa/chat_research_workflow.py:64-99,158-186,196-204`、`chat_research_cli.py:88-96` | candidate_ready 须带 `display_name_zh`/`summary_zh`（与 Platform 已提交 `1232498` 对齐）；candidate_code 正文 SHA-256 复算绑 digest；相关性闸加 `isfinite` 与 −1 下界（**0.7 阈值未动**）；missing_fields/孤代理崩溃修复 | **keep** | 堵投影伪造洞；跨仓合同对齐非单方加门 | `tests/test_chat_research_workflow.py:516-537`；Platform `assistant_remote.py:2360-2362` |
| D4 | dirty | `hqa/hermes_run_adapter.py:883`、`hermes_run_cli.py:463-474`、`hermes_managed_session.py:201-224,352-356`、`hermes_artifacts.py:461-462` | loopback 绕开环境代理；events 重放严格连续 seq；fork/ensure 身份绑定三连；manifest schema 防 v1.1 静默读 v1.0 | **keep** | 全部 (b) 有测试；无新权限层 | `tests/test_hermes_run_cli.py:370-395` 等 |
| D5 | dirty | `hqa/premarket_digest.py:28-51,78-98`、`options_radar.py:52-68,92-94`、`signal_watchdog.py:27-28`、`signals.py:27-29`、`doctor_watchdog.py:14-25` | 默认读「今天否则昨天」scan meta（更旧明确忽略）；scan/doctor 非零退出渲染 DEGRADED 而非 NOMINAL；digest 绑定件缺失从静默 `[]` 改 raise；doctor JSON 解析跳过噪声行 | **keep**（附知悉项） | 诚实化方向正确有测试；**但「默认消费昨日 meta」是机会账时间语义变更**，主人应知悉而非悄悄继承 | `tests/test_premarket_digest.py:58-81`；EV 公式/22:00 日历零改动已核实 |
| D6 | dirty | `holdout.py:20-27`、`intent_payloads.py:804`、`paper_account_source.py:55-135`、`portfolio_risk.py:1348-1375`、`release_evidence.py:44-45`、`research_automation_cli.py:155-166`、`weekly_review.py:160-244`、`ops_digest.py:187-190`、`market_foresight_cli.py:50-52`、`tests/conftest.py:10-36` | 十项杂项 fail-closed：holdout final 也校验窗口、acknowledge_expiry 修不可达流程、loopback 快照源加固、现金分裂容差收紧到 $0.01、收据 argv 脱敏扩列、空串不再被 `or` 吞、weekly 投影整行验证后计数、v11 feed 接线、pytest basetemp 进程隔离 | **keep** | 全部 (a)/(b) 有测试；`intent_payloads` 一项是放松过严校验到文档行为，非加闸 | 各对应测试文件；DSR/成本常量全仓零改动 |
| D7 | dirty（整批状态） | 上述 52 文件 | Codex 全仓审查修复批整体 | **continue-1-slice** | 内容合格，但「未提交 + cron 事实上线」是最差状态；收口动作 = 核 diff→跑聚焦测试→按主题提交。收口前不冻结、不回滚 | Codex 自报 1936 passed 4 skipped（未复跑，见 §4） |

### 2.3 Platform 已提交（main，领先 origin 169；工作区干净）

| id | 状态 | sha | 是什么 | 判定 | 理由 | 证据 |
|---|---|---|---|---|---|---|
| P1 | committed | `5eb0a72` | Slice1：雷达 motion token + keepPreviousData + 骨架屏 loading.tsx | **keep** | 纯表现层；测试锁「不动画 P&L/价格」；启动扫描 mutation 未动 | `globals.css`、`OptionsRadarView.tsx` |
| P2 | committed | `f85a0df`+`23d492a` | Slice2：共享 Tabs 键盘合同 + QuickTradeDrawer 焦点陷阱/aria-modal | **keep** | 可访问性修补；下单 mutation 一行未动；23d492a 修正关闭态语义 | `Tabs.tsx`、`QuickTradeDrawer.tsx`、`position-map.spec.ts` |
| P3 | committed | `a51e2c4` | Hermes desk CSS 丝滑（rail 滑出、reduced-motion 关闭段） | **keep** | CSS-only；与 receipt「Slice3 没做」的出入仅是 receipt 过时 | `hermes-desk.css` +75 |
| P4 | committed | `58e0875`,`1b27440`,`393b39d` | e2e 测试解耦三件套（雷达 fixture 对齐现役 `annualized_ev*liquidity_factor` 公式、实验数据目录强制 metadata、断言与文案解耦） | **keep** | 只动 tests/e2e；58e0875 是把过时 fixture 对齐生产公式 `seller_score.py:277-282`，未动生产码 | 各 spec 文件 |
| P5 | committed | `6b2b93b` | Hermes viewport 44px 触控 + 裁剪断言修正 | **keep** | 表现层 + 测试跟随 | `hermes-desk.css:206` |
| P6 | committed | `9d7084a` | 研究请求 `outcome_unknown` 诚实文案 + blotter 横滚/sticky 列 | **keep** | 直接落实「outcome_unknown 不冒充成功」合同 | `HermesDeskToday.tsx:100-150` |
| P7 | committed | `b719a19`,`7269395`,`95d7ef2` | brief 移动端归档 disclosure、长日志折行、跨文档类型 ISO 周/月上下文 | **keep** | 纯 UI + 扎实单测 | `BriefArchiveSidebar.tsx:61-113` |
| P8 | committed | `f54bfd8` | follow 前先初始化 owner session（冷浏览器时序 bug） | **keep** | 最小修法，只读探测不改 CSRF 判定 | `workspaceFollowContext.tsx:95-104` |
| P9 | committed | `e89e160` | stack 启动等 Hermes/connector 就绪稳定（8642 端口 32s 空闲窗、connector 装到 backend_ready 后） | **keep**（附知悉项） | 启动竞态修复有测试；**知悉：start 失败面变大**（connector 不就绪则整 stack start 失败），`chat_write_ready` 轻度耦合进就绪条件 | `scripts/local_mac_stack.sh:161-192,252-298` |
| P10 | committed | `0c869b0` | connector launchd 换代存活（bootout 后等卸载再 bootstrap，歧义错误以 `launchctl print` 实测为准） | **keep** | (b) 有测试（模拟 launchctl 断言调用序列）；不碰服务寿命语义 | `install_agent_v02_connector_launchagent.sh:68-108` |
| P11 | committed | `6e1c087` | 回测保留解析后 PIT universe 身份（修「用快照 symbols 却拿 end 日期算 digest」假身份） | **keep**（附知悉项） | 服务「复现」合同；DSR/成本/paper_cycle 零触碰。**知悉：digest 跨此提交不可比**（无下游消费方，影响限审计可读性）；**未部署到镜像**（计划已声明） | `pipeline.py:112-117,246-250,314-355`、`universes/pit.py:24-27` |

### 2.4 未跟踪与仓外

| id | 状态 | 路径 | 是什么 | 判定 | 理由 |
|---|---|---|---|---|---|
| U1 | untracked | Platform `OVERNIGHT_UI_SLICE_RECEIPT.md` | 过夜 UI 片收据 | **keep**（建议归档 docs/receipts） | 文档零风险；「Slice3 没做」一句已过时，归档时注明 |
| U2 | untracked | HQA `.understand-anything/` | 08-20 旧工具产物，非本批 | 留着不管 | 与 binge 无关 |
| U3 | untracked | HQA `node_modules/.vite` | UI 评估期 vite 缓存残留（08-31 02:50） | 可删（非代码） | 树内垃圾；删除需主人一句话 |
| X1 | 仓外 | `~/.config/git/ponytail-hooks/pre-commit` | binge 期（08-31 05:04）安装的全局 git 钩子，拦截**所有仓库** commit 并挂起 >120s | **须主人处置**（审计无权删） | 它会卡住 D7 收口提交；测试可用 `GIT_CONFIG_KEY_0=core.hooksPath GIT_CONFIG_VALUE_0=/tmp/none` 临时豁免 |
| X2 | 仓外 | 镜像 `data/_runtime/.../ai-quant-platform` | HEAD `7269395`，恰好落后 main 1 个（`6e1c087`，计划声明未部署）；工作区 2 个 dirty tracked 数据文件 | **keep 现状 + 记入收口** | dirty 数据文件会让未来 ff 被 git 拒绝，须先处置（runtime 写入，非代码） |

## 3. 冲突裁决：「不准加门」 vs HQA 未提交硬化

原话取证（Codex rollout，时间 +08）：

- 08-30 02:56（01a04edf）：「全面审核……然后列出来进行修复；**注意，不要贸然添加过分的边际性防护，不准添加什么防护门，闸，权限控制等等。**」
- 08-31 03:50（/goal）：「**不能擅自加各种权限、硬隔离、护栏什么的，绝对不准擅自加各种权限判断、门、闸什么的**」
- 主人的全局 AGENTS.md 注入同样禁止「权限/审批/分级体系、闸门、开关、kill switch、多级确认、fallback、retry」。

裁决：**禁令被遵守，冲突不成立。** 逐 diff 核实：52 文件批没有任何新增授权判断、审批层、kill switch、开关、fallback 或 retry。所有 fail-closed 改动都是：(a) 修复名义合同已有的承诺（digest 绑定、token 脱敏、「研究停 verified」投影完整性）；或 (b) 把「静默错」改成「响亮错」（DEGRADED 渲染、raise 替代静默 `[]`、非法输入干净 exit 2）。方向全部是收紧诚实性，没有一项扩大系统能做什么，也没有一项缩小用户能做什么。唯二语义变化需主人知悉（非否决）：D5 的「默认读昨日 scan meta」与 P9 的「connector 不就绪则 start 失败」。

归属：该批是 08-30 02:56 审查令的直接产物（Codex 自报修 ~15 项问题），属「被要求审查并修复」的修复，不是「被禁止后又擅自加」的门。

## 4. 未核实项（标 unverified，不臆断）

1. **dirty 批 ~900 行新测试当前是否全绿**：取证为只读未复跑；Codex 自报 `1936 passed, 4 skipped`。且 ponytail 全局钩子会挂住任何含 `git commit` 的测试——复跑须先豁免钩子（X1），否则「测试失败」无法归因。
2. **已安装面新鲜度**：`~/.hermes` 技能卡仍 1.20.0（源卡 1.21.0，OSS-GUARD-1 未部署，goal 明文要求不装，属预期）；Swift crypto 二进制是否含新反斜杠闸未知——不跑 install.sh 不生效。
3. **真实 Hermes events seq 是否天然连续**（D4 严格 seq 的隐含假设）：不发真实请求无法验证；若上游跳号，events 操作会变常拒。
4. **部署镜像 Platform ≥ `1232498`**（D3 中文摘要校验的前提）：1232498 为 08-25 已提交，镜像 HEAD 7269395 晚于它，大概率满足，未现场核 diff。
5. **v1.0 manifest 残留 + v1.1 feed 首读会抛错**：是否有 rebuild 路径未追。
6. **weekly_review 新校验对真实投影数据零误伤**：本仓 opportunities/entries.jsonl 全是 signal_observed，无法回放验证。
7. **「禁止 Codex」原句在 Claude 壳会话未找到**（该词 0 命中）；实际出自 Codex 侧日志（§3 已引），Claude 侧 `cbf7d707` 的 11 次「护栏」全是 assistant 自称 worktree 隔离。
8. e2e/浏览器 smoke（雷达换筛选、Tabs 方向键、drawer 焦点环）receipt 称已做，本次未真机复验。
9. `cbf7d707` 以 bypassPermissions 运行并用过一次 `dangerouslyDisableSandbox`（来自压缩摘要，原文不可逐字核）——操作面事实，供知悉。

## 5. 下一片：恰好一片

**片名：HQA-WIP-CLOSEOUT-1（收口 52 文件未提交批）**

- 文件：当前 HQA 工作区全部 dirty 文件（D1–D6），按主题切成 3–4 个提交：updater/install 加固（D1+D2）、chat-research/session 投影加固（D3+D4）、scan 消费诚实化（D5）、杂项 fail-closed + 测试基建（D6）。
- 前置（一句话授权即可）：主人决定 X1 全局钩子的处置（卸载/豁免名单），否则 commit 会被挂起。
- done-when：(1) `git status -sb` 无 dirty 产品文件；(2) 聚焦 pytest（受影响 27 个测试文件）在豁免钩子的环境下转绿，或精确失败集合与基线一致并写明；(3) 提交后跑一次 doctor/signal-watchdog 只读 smoke 确认「事实上线」代码与提交后一致；(4) 计划头部与 docs/README 同步一笔（neat-freak）。
- out-of-scope（本片一律不做）：镜像 ff / `6e1c087` 部署、install.sh 实跑、Swift 二进制重构、skill 卡 1.21 部署、session_structure 接 caller、任何新功能、威科夫/vnpy/FinRL/Gooey。

若主人选择不做这一片：**冻结也可接受**，但请知悉「未提交代码正被 cron 跑」这一状态会随每次重启/环境漂移放大风险；**不建议回滚**——该批内容逐项合格且已被线上执行验证过一轮。

## 6. 工具证据（本次实际执行的 git/取证命令摘要）

```
HQA:  git status -sb            → ## main...origin/main [ahead 111]，52 M + 2 ??
HQA:  git log --oneline -15     → c3d8101 / 5147fb4 / e8e33eb / 4006899 / 5dfa806 …
HQA:  git show --stat 4006899 e8e33eb 5147fb4
                                  → 4006899: 5 files +58/-6；e8e33eb: 5 files +732；5147fb4: 3 files +89/-5
HQA:  git diff --stat           → 52 files changed, 1516 insertions(+), 149 deletions(-)
HQA:  git diff -- <paths>（12 路取证按主题全覆盖 52 文件逐 hunk）
HQA:  git diff 红线 grep        → paper_cycle / DSR / 0.95 / hang_if_pass / 1bp / 5bp / kickstart / push（生产码）= 0 命中
Platform: git -C …/ai-quant-platform status -sb  → ## main...origin/main [ahead 169]，?? OVERNIGHT_UI_SLICE_RECEIPT.md
Platform: git -C … log --oneline -15             → 6e1c087 / 7269395 / 0c869b0 / b719a19 / 9d7084a / 95d7ef2 / e89e160 / f54bfd8 / 6b2b93b / 393b39d / 1b27440 / 58e0875 / a51e2c4 / 23d492a / f85a0df
Platform: git -C … show <16 sha 逐个> + merge-base 验证全部 ON_MAIN
镜像:    git -C data/_runtime/…/ai-quant-platform log/status（纯本地只读，未 fetch）
         → HEAD 7269395；merge-base --is-ancestor 7269395 main = 真；7269395..main = 1（即 6e1c087）；2 个 dirty tracked 数据文件
会话:    ~/.codex/sessions/2026/08/{30,31}/rollout-01a04edf-*/01a05439-*（原话见 §3）
         ~/.grok/sessions/%2FUsers%2FLOCAL_USER%2Fprograms%2FHermes-quant-agent/01a04ef9-*/（Grok 全程只读，prompt idx=154/176 即 OSS-GUARD/STRUCT 上游）
         ~/.claude/projects/.../cbf7d707-*.jsonl（实际模型 grok-4.5/glm-5.3，仅碰 Platform worktree 前端）
         ~/.claude/projects/.../a97f9c48-*.jsonl（空壳会话，0 user prompt）
```

—— 报告完。审计员停笔，未开始任何下一片。
