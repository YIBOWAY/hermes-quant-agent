# 统计严谨与减法计划（Phase B）

状态：**已被接班**（2026-08-17 起）。接班文件
[`2026-08-17-desk-honesty-and-watch.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/plans/2026-08-17-desk-honesty-and-watch.md)。
R1–R6 已落地；§2 观察日/化石与 §5 S 系列原文搬进接班计划，不要按本文未完成方框续写。
本文按前任 §0 接班了
[`2026-08-13-personal-quant-assistant.md`](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/plans/2026-08-13-personal-quant-assistant.md)，
不是 `D-35`。前任第 0–4 步已收口。

产品名不变：个人量化助手。编排层 Hermes-quant-agent，领域后端 ai-quant-platform。

## 1. 产品合同（原样继承，一个字不改）

本机、单用户、模拟盘。每天只做五件事：**盯盘、复现、回测、已挂上的策略每天跑、看效果**。
`live_trading_enabled=false`。LLM 只做研究与摘要，交易决策全部走确定性代码。
双引擎通过 ≠ 挂上；挂上必须绑候选 digest；模型说做过必须有**无正文收据**。
公开 composer / `chat_write_ready` 保持关。手工 Scene-B 与任何 live 资格仍走 Gate 1/2/3。

**别做清单**（与前任 §8 一致，继续列为禁区）：多空辩论交易员、第三条研究车道、
为完成任何步去造观察日/造数据、LLM 碰订单路径、把视觉大改当完成条件。

## 2. 继承的未完成事项（本文任何切片不得碰）

- **观察日**：live `hung_count=0`。等主人明文挂上一条绑 digest 的候选后，按前任
  §5「每日观察驱动」两步走：先书面核对 mandate=revoked、worker=false，再
  `launchctl load` `com.aiquant.d34-paper-cycle`（模板已就绪、默认不加载）。
  禁止把 `QS_D34_WORKER_ENABLED=true` 当观察开关。
- **化石**：live 4 个 `not_book_bound` 仓、隔离夹具/种子仓，只读可见，不计官方账。

## 3. 为什么接班（2026-08-16 复盘结论）

方向没偏，复杂度预算花错了地方。业界第一杀手是**多重检验过拟合**，
而双引擎只验证「实现对不对」，没有任何东西验证「是不是试出来的」。
下一程把工程量从「权限/多栈」腾到「统计严谨、成本同口径、宇宙质量」。

## 4. 施工切片（每片一次 `/quant-goal` 调用，做完停，主人复核再开下一片）

施工地点不变：主 checkout 或 `${HOME}/programs/.worktrees/` 下有名字的 worktree。
部署镜像只 fetch/ff。每片：**先写失败测试，再改代码，pytest 全绿 + 无正文收据，本地提交不推**。

| 片 | 内容 | 完成的样子 | 片内禁止 |
|---|---|---|---|
| R1 | **已完成（2026-08-17）** | Trials 台账 + DSR 准入 | append-only 台账（平台回测 + d34 Qlib 实验各落一条）；准入打 performance+DSR，挂上时对实时台账复核，curve-fit 幸存者拒 `dsr_failed`，无 performance 拒 `dsr_performance_required`；零方差退化 trial 不进族 | 收据：真 Futu 回测落 trial；60-trial 噪声族 DSR=0 拒收。**审计（2026-08-17）**：d34 臂缺 import 出生即炸，`bc7972f` 修复；「DSR=0」实测 0.314（拒收成立） |
| R2 | **已完成（2026-08-17）** | 论文复现窗口截止发表日 | `hqa/paper_window.py`；`--published-at` 截窗，config 携带经验证的 contamination note（binding verifier 只认常量原文） | 收据：截窗/OOS 标注/无样本期拒绝三连 |
| R3 | **已完成（2026-08-17）** | paper broker 与回测同成本 | `PaperAccountSettings` 1bp+5bp 单一配置源；sleeve 成交滑点+佣金入账；手动单走计费 broker；限价买单预留含费；plan-then-commit 重平衡按成本预留（+1bp 舍入缓冲） | 收据：真 Futu SPY 往返，买 776.7282/卖 775.9518，佣金各 $0.01。**审计：未复现**（两仓账户零成交、无落盘产物）；一条陈旧测试已由 `bc7972f` 对齐。**`5f427b4`**：d34 worker replay 的最后一对 1bp/5bp 字面量改读 settings，四条计费路径同源 |
| R4 | **已完成（2026-08-17）** | 因子相关去重 | 挂上时对全部已挂候选的 returns 算 Pearson，>0.7 拒 `correlated_duplicate`；hang 收据与 sleeve 元数据记 max corr | 收据：twin=1.0 拒、shuffled=-0.07 放行。**2026-08-17 加固（`5f427b4`，阈值 0.7 未动）**：replay 准入携带 `return_dates`，去重按日历日对齐（`date_aligned_correlation`）而非位置对齐——同序列错窗口不再误判孪生，<20 共享日诚实记不可测 |
| R5 | **已完成（2026-08-17）** | 评价补强 | metrics 加 sortino/calmar；`calculate_ic_ir` + `calculate_ic_decay`（1/5/10/21）；`cost_sensitivity_verdict` 2× 成本裁决在挂上闸执行（有 turnover 记录时） | 收据：真回测 sortino 3.135/calmar 2.856；churn 判例 2× 成本净收益 -17%。**审计：sortino/calmar 与 -17% 均未复现**（台账无对应 trial；95 只重跑实测 2.055/2.554）；2× 闸当时真实路径不可达，`bc7972f` 接通 turnover 来源 |
| R6 | **已完成（2026-08-17）** | 宇宙 PIT 基建 + 扩容重跑 | `universes/pit.py` as-of 解析 + digest；回测结果与 trial 记 `universe_snapshot_digest`；种子 liquid20 + nasdaq100-core(95, static 标注)；95 只真 Futu 动量重跑 | 收据：sharpe 1.30/ret 43.6%/dd 31.6%，标注「研究结论，非幸存者偏差免责」。**审计：独立重跑逐位复现**（trial 幂等去重）；trial 级 snapshot digest 与 PIT 生产接线由 `bc7972f` 补齐 |

R1–R5 互相独立可按序执行；R6 最大，做之前主人确认 Futu 配额与数据量。

## 5. 减法（S 系列：**主人逐项明文授权才动**，`/quant-goal` 禁止自动施工）

| 项 | 内容 | 前置条件 |
|---|---|---|
| S1 | 隔离预览栈（:3002/:8876/quantplatform_coo）语义并回 live，结束三栈并存 | 主人明文「并栈」；coo-unify 分支先行合流 |
| S2 | 权威层减法：mandate/version CAS、人闸收缩到「涉及真实资金路径」的最小集合，纸面研究全走收据+digest+audit | 主人明文「砍权威层」，逐闸点名 |
| S3 | LaunchAgent 收敛：值班 cron 一组 + 观察 agent 一个 + 平台服务，其余退役 | 主人明文「收敛 agent」 |

保留不可简化的三条底线：**收据真实性、digest 绑定、实盘常关**。其余皆可减。

## 6. 红线（继承前任 §6 全部，新增三条）

前任全部红线有效（live 关、只跑已挂、挂上绑 digest、收据、不重放 migration、
不改镜像、不自动推 main、四只 ETF ≠ 横截面……）。新增：

- **不得为让任何指标「看起来过」而调宽阈值**。DSR、成本、去重阈值的改动是行为变更，
  要主人明文点头，并在计划里记一行。
- **Trials 台账 append-only**，不许删改历史 trial 来「洗白」一个候选。
- **`/quant-goal` 一次只跑一片**，做完停；无界续跑、自动开下一片、顺手做 S 系列，
  都算违规。

## 7. 执行协议：`/quant-goal`

命令形态：ZCode 技能 `quant-goal`（`~/.agents/skills/quant-goal/SKILL.md`）。
调用：`/quant-goal next` 或 `/quant-goal <片号>`。每次调用：

1. 读 `docs/README.md` → 唯一现行计划（本文）→ 定位目标片；
2. 前置检查（两仓状态、服务在跑、无未收口改动）；
3. 失败测试 → 实现 → 全量 pytest → 无正文收据（API/CLI/页面实测）→ 本地提交 →
   镜像 fetch/ff + 必要重启；
4. 填验证清单（每项附真实证据）；
5. **停**。交收据包，等主人复核。禁止自动开始下一片、禁止碰 S 系列、
   禁止 live/mandate/推远端/制造观察日。

## 8. 每做完一片

neat-freak 只改现行文档（本文 + `docs/README.md` 的「实际做到哪里」），
不往历史计划里追加「现已上线」。
