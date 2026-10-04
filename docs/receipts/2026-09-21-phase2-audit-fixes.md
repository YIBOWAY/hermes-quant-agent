# 审查修复批实施收据（2026-09-21 起，2026-09-22 收尾提交）

依据：2026-09-21 对 Phase2 实施报告的独立对抗式复审（两仓 11+3 维度，148 个子代理逐发现双人复核；
基线 HQA `9c070c2` / Platform `5eefada0`）共确认 43 项发现。本批全部修复其中可由工程闭合的项，
另登记需要主人裁定或属于外部条件的事项。两仓仅本地提交；未部署、未重启任何服务、未重启
paper-cycle/研究 worker、未推远端。安全红线未动（`AUTHORITATIVE_ENABLED` 仍为 False、
live_trading/kill_switch 未触、DSR 0.95/相关 0.7/1bp+5bp 阈值数值未变、冻结产物字节未改）。

修改代码会使既有 code_digest 注册按设计失效（旧资格不迁移到新代码），首个正式切换需重新取得
资格——这是既有契约，不是本批新增约束。

## 修复清单

### A. Platform · 准入与资金闸门

- **只读投影不再依赖同进程暖证明**（原缺陷：冷进程里合格候选被投影为"不可启用"且界面隐藏动作）。
  新增 `admission_v2.project_new_capital_eligibility`（只读、不执行任何资格生产程序），
  `assistant_remote._project_activation_eligibility` 改用它；投影通过时返回标识
  `preflight_on_enable`（前端按"首次启用时将执行完整资格预检"的中性文案展示，不再归入否决语气）。
  真实启用路径仍走锁内 `verify_locked_new_capital` 全量预检，未动。
- **资金/替换授权改为"常量 AND 激活"双条件**：`authority_configured = AUTHORITATIVE_ENABLED and
  activation.configured(...)`。原实现"常量 False 时仅凭数据目录里的 activation.json 即可授权"
  已证伪并关闭。注意：这同时意味着现行常量 False 下 v2 任何资金授权都拒绝；首个真正配资的切换需要
  主人显式打开常量并安装激活，这是刻意收紧。另外，凡协议冻结过 activation 绑定的，每次资金判定
  都要再证该绑定，不再因常量开启而跳过。
- **切换安装后旧 parallel 作业不再能拿新资金**：新增 `capital_requires_authoritative_job`，挂在
  `hang_candidate` 与 `_process_plan` 的资金交汇点，fail-closed（`activation_parallel_capital_blocked`）。
  并列阶段（未安装切换）旧行为不变。
- **范围外权威输入进入明确终态**：原因含 `activation_input_outside_frozen_scope` /
  `activation_protocol_binding_invalid` 的评估不再永久停在 `admission_waiting`，落
  `activation_blocked` 并保留首条原因；可重试的 `not_evaluated` 行为不变。
- **behavior_review 的 `advisory_status` 不再出现 pass 形残留**：reference 判定为 not_evaluated 时
  同步为 not_evaluated。

### B. Platform · 替换/报告生命周期

- **跨版本成绩警示令牌统一**：统一常量为 `cumulative_sleeve_history_across_versions`
  （`strategy_replacement.PERFORMANCE_SCOPE_ACROSS_VERSIONS`），三个写入点全部使用；
  前端改用 `lib/strategyLibrary.ts` 的同名导出常量；`strategy_library` 读取时对存量旧拼写
  （`_spans_versions`）做映射兼容；新增跨语言契约测试 `tests/test_strategy_replacement_ui_contract.py`
  （后端常量必须出现在前端源码、旧拼写不得回场、替换流程只发新拼写、旧行仍可展示）。
- **单仓版本边界不可核验不再拖垮整份模拟复盘**：`paper_evaluation.build_paper_facts` 按仓降级
  （该仓标 unverifiable+中文原因），其余仓与汇总不受影响。
- **replacement 挂起判定先归因本仓**：他仓或无法归因的损坏 replacement 日志只登记警告记录，
  不再冻结全部 d34 仓的调度；属于本仓的损坏仍 fail-closed。
- **恢复路径可诊断**：`_recover_locked` 的书绑定 CAS 变化写入 journal error 并落
  `recovery_required`，不再是裸 ValueError 无痕迹。
- **trial 身份改用帧内容摘要**：`strategy_library` 的 trial identity/validation_prices_digest
  不再绑定 parquet 文件字节；数值相同则身份相同（pandas/pyarrow 升级不再虚增试验族）。

### C. Platform · 数据/输入层

- **"无 provider 请求"改为真实断言**：`prepare_current_phase2_inputs` 的 manifest `provider_requests`
  来自 sys.modules 扫描（导入时点快照 + 运行后复查），不再是硬编码 0；扫描范围写入注释
  （只能证明没有新增 provider 模块加载）。
- **新增价格-成员期对称隔离检查**：价格历史结束早于成员期起点的标的按
  `price_history_ends_before_membership` 隔离（VIAC 类不再计入 loaded）；SPY 基准豁免。
- **同发行人双类别股显式登记**：manifest 新增 `same_issuer_dual_class` 块（issuer 前缀从原
  overlay 推导、逐月 ticker 列表、计数），usage_restrictions 追加口径说明。**不改折叠、不重跑
  结果**——宽度口径的取舍（双类别股是否各计一只）仍待主人裁定。
- **成员快照 staleness 守卫修复**：改按实际天数（>45 天触发），替代结构性不可达的月份比较。
- **wide_universe docstring 按两条路径说清独立性边界**：`research_identity` 路径的身份事实由
  成员网格推导这一点如实写明（原措辞声称三者独立）。
- **源摘要去重版本化**：`scorecard._source_digest` 分 v1（evaluation+scorecard，历史已导入 run 的
  口径）与 v2（再含 wide_factor_set/wide_universe/wide_universe_scorecard 与构建脚本）；
  新导入记录版本标记与扩展摘要；`scorecard_service` 两处 stale 判定接入版本化比较
  `provenance_is_stale`，存量 run（含线上 wide-0ac76989e4f088ccf276）按 v1 比较、不会因此变 stale。

### D. HQA · 研究次数账

- **派发结果单调**：已记录的 `unknown` 不再被 `rejected`/`unknown` 覆盖；只允许
  unknown→submitted 并写 `resolution`（含原 unknown 时点）；report 新增 `resolved_unknown_*` 明细，
  `unknown_submissions` 真实计数不归零；已 `rejected` 的 attempt 不允许再派发
  （CLI exit 2 `intake_already_rejected`）。
- **单位显式化**：每提案最坏验证数的 `VALIDATIONS_PER_PROPOSAL=2`（baseline+augmented）常量写入
  预留记录；report 同时给出提案预留数与最坏情形回测数；模块注释写明单位约定。历史账本行不动。
- **额度证据绑定**：`plan_verified_public_pilot` 只接受按每周证据动作推导的固定默认额度
  （continue=2/方向，archive/data_build=0，total=∑）或验证者收据未来内嵌的预算；手填额度
  （例如各方向 100）被 `public_pilot_budget_not_evidence_bound` 拒绝。本机实测现有 W38 账
  （{0,2,0}/总 2）与新规则一致；`frozen-budget/budget.json`、`verified-week-v2/budget.json`
  （各项 2/总计 6）是修复前手填产物，保留为历史、不可用于重建。
- **duplicate 标记不翻牌**：已记录 job 的 attempt 的 `duplicate_submission` 不再被后续回包改写；
  并发同包投递有专属回归测试。
- **本地证据摘要规则显式化**：`local_evidence_digest_body`（排除 `evidence_digest` 与 `transport`）
  同时用于校验与写入侧；已发布旧包不改写，历史兼容注释保留。

### E. 证据身份与勘误（主线直接执行）

- **周计划身份不再绑定检出目录**：`public_pilot_evidence.trusted_sources.script_path` 改为仓内
  相对路径（内容仍由 `script_sha256` 绑定）；相应测试改用仓根定位。今后新证据在不同检出目录的
  摘要一致；已发布旧摘要保持原样（勘误见 weekly-trust README 追加段）。
- **主收据勘误段**（`docs/receipts/2026-09-20-phase2-implementation.md` 末尾）：恢复坐标两处不一
  但同 blob、467635 的真实出处文件、163,398 行 vs 155,051 有效、"0/2/0"三元组口径、02fc42f2
  产物位置、10:39:59 HQA 镜像 ff 至 9c070c2 的补登记。
- **证据分层入仓**（commit `776c9da`，131 文件）：此前整体未跟踪的 `independent-review/`（T2.5
  冻结语料与 43 份成对校验——Platform `admission_qualifier` 的 `_REVIEW_BUNDLE` 依赖它可复核）、
  OSAP 官方核查五件（自 owner worktree 逐字节复制，两侧 SHA 一致）、JUnit、各子目录 manifest、
  次数账 `managed-compute-2026W38/state.json`。~1.4GB 大宗载荷保留本机，逐文件 sha256 登记于
  `LOCAL-ONLY-MANIFEST.sha256.txt`（7,420 项）；权限位复原说明在 weekly-trust README。
- **`audit_full_gate_current_e294.py`**：代码根与证据根改为 `QS_AUDIT_CODE_ROOT`/`QS_AUDIT_BASE`
  可覆盖（原硬编码 worktree 已推进导致脚本断言失败）。
- **AGENTS.md** 两处过时禁令加替代指引（paper 路径、"实际启用收据"）；**runbook** 明示次数账是
  提案单位且有范围，安装的 wrapper 可绕过。
- **docs-inventory.md**：763（md 快照）与 778（json 快照）的口径差异注记。

### F. 前端（deploy 前尚不可见）

- `StrategyLibraryPanel`：跨版本警示改为读共享常量；全部 stale 时历史列表直接入主区渲染
  （不再有空白带名 landmark）；`candidatePresentation` 新增 `preflight_on_enable` 中性文案。
- `ResearchEvaluationView`：边际贡献按 reason 分支（"未做组合对比（未提供组合收益）"）；记分卡
  页头显示该卡自己的来源与数据窗；「逐月覆盖与已知限制」补展示 authority/research_status 与
  18 条 usage_restrictions 原文；隔离标的原因以"符号 + 技术原因原文"分行展示，不再中英混拼。

## 验证证据（`evidence/2026-09-21-audit-fixes/`）

- 平台最终全量 pytest：5128 项 / **0 失败 / 0 错误 / 254 跳过**
  （JUnit `platform-final-after-lint.xml`，日志同名 .log；退出码 0）。
- HQA 最终全量 pytest：1963 项 / 1954 通过 / 4 跳过 / **5 失败全部在 `tests/test_install`**——
  该文件与其目标脚本 `scripts/hermes/hqa-hermes-compatibility-watch.sh` 由迁移工作流
  `9566d5d` 同日改写（断言比较 `.../hermes` 与 `...-hermes` 安装路径），与本批改动模块零交集
  （grep 无 import 交叉）；迁移收据已把这类迁移前合同检查失败登记为历史。此 5 项归迁移工作流收尾，
  不属于本批。
- 前端 vitest 全量 860/860，`tsc --noEmit` 与 `eslint` 均为 0。
- ruff：本批全部改动文件干净；assistant_remote(4)/strategy_library(1)/research_delivery(2)
  的 E501/SIM10x 是 HEAD 基线既有历史违规，未触碰。
- 每个缺陷修复配套"先红后绿"的新增测试；两处既有断言按新契约更新且有据：
  `test_factor_scorecard.test_read_flags_stale_and_missing`（v2 账以扩展摘要为准，另增
  v1 失配仍判 stale、v2 仅改旧字段不判 stale 两条反向断言）、
  `test_public_pilot_evidence` 的脚本路径读取（改为仓根相对），强度均未降低。

## 未做与边界

- 未部署/未重启/未发布：线上站点在本批代码发布前仍是修复前行为（前端六项需构建后生效）。
- 不动任何冻结产物、阈值、资金红线；不动迁移工作流的在途文件与已安装状态。
- 留待主人裁定（工程不能代替决定）：T2.5 三路径（现方法"高检出+零阻塞误报"不可兼得的终判）、
  双类别股宽度口径（本批只做显式登记）、是否打开 AUTHORITATIVE_ENABLED 启用首个配资切换。
- 已知残余登记：`full-gate-control-c3-independent-review.json` 为脚本输出与一次性核查的复合
  （其中 `actual_trade_dates` 无遗留产出脚本，本轮按来源登记；若再引用须重建检查脚本）；
  v4 宽宇宙输入为绝对路径本机数据（gitignore artifacts），换机不可再生，依赖
  `output-digests.json` 与本地 `LOCAL-ONLY-MANIFEST.sha256.txt` 完整性兜底；
  前端测试环境无 jsdom/happy-dom（交互逻辑仅静态渲染测试与浏览器验收）。

## 2026-09-22 追加：恢复令生效与 W39 周账（重封包）

- 主人恢复令已于 11:10 生效：研究总监 `RESEARCH_STATE.active=true`、持续研究 routine 恢复（每 15 分钟一次，
  Asia/Shanghai）、日结仍 18:15 不动；边界同既有纪律（研究-only/T0 默认不配资/不改 policy/成败全量交付/
  不索取收益目标）。KAER20 的磁盘终态核实为 09-12 的 quality_rejected（总监正确纠偏了我转述中的
  ready_for_qa），不插队不重投。
- 首次按新规则初始化 W39 被如实拒绝两次：`public_pilot_budget_not_evidence_bound`——根因是冻结的
  `public-price-pilot` 包钉着本批修复前代码的 `loader_sha256`/`verifier_sha256`（wide_universe.py 与
  public_pilot_evidence.py 昨天被修），`trusted_source_version_mismatch` 按设计拒绝。这正是
  "钉代码字节的包在代码变动后必须重封"的预期行为。
- 处置：`evidence/phase2-implementation-20260920/public-price-pilot-resealed-20260922/` 用当前代码对原冻结
  输入完整重跑得到；与原包逐字节对比，全部数值文件（signals/labels/月度统计/覆盖/审计/快照）一致，仅三个
  SHA 传播字段不同（config.loader→config_sha 链）——**修复批对研究数值零影响**由此获得一份实证。
- W39 账已建：manifest SHA `91c41b16…`，plan_digest `b4ebb39a…`；三方向裁决与 W38 逐位一致；0 预留 /
  2 剩余 / 0 提交。细节与边界见 `evidence/phase2-weekly-trust-20260922/README.md`。
- 本批修复至此完成其自身的自然采用：周收敛额度在新规则（证据绑定默认）+ 修复后代码下真实生成。
