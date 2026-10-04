# Grok研究可信接线与版本恢复修复（2026-09-23）

状态：本轮修复已实现、隔离验证与本地发布/正式模拟页验收完成；总体交付 **PARTIAL**，正式旧仓恢复与Phase2剩余资格/外部/自然证据仍阻断。
范围：HQA现行计划§8/§12与本轮用户明确任务；未做全项目重新审计。

## 断点与原工作保护

- HQA源6b454629、Platform源54819106。HQA原README/计划/两提示词及未跟踪证据保留，原跟踪文件WIP补丁另存本轮证据目录。
- Platform镜像54819106；HQA镜像e1205d3c；Platform镜像两个行情生成CSV原有脏改保留。
- 正式账仍在HQA下的Platform部署镜像data，不是Platform主仓data。
- 10:57正式34项，11:12正式35项（1历史completed/34质检拒绝）。新任务自然增加不当异常，不把提交数当独立因子数。
- 后端PID5499始于09-21 13:32；磁盘虽已更新，开工时不能证明常驻模块全部重载。
- 正式policy维持parallel/auto_enable=false；recipes.json和activation.json缺，AUTHORITATIVE_ENABLED=False。

## A：版本根因与恢复边界

正式Grok定义原SHA c0e095655981f6662f3d8320a1804725470a1336e3367bbceba0e8e368e5f4b1，定义digest a75edc7e728285bd32b8b299223a201113b7c42bae255f3fb32b2b9c879d9f1a。
26项指纹中5项变化；3个结果输出文件、信号错误分类及成交服务。成交服务实质更改了窗口、重试、锁内准备/提交与数量/摘要校验，不是可免验的注释变化。

- 旧源码拒绝执行是正确行为；缺陷是版本替换入口先要求旧源码与当前相同，导致真正需要升级的旧仓无法进入重验流程。
- 新增有明确用途的历史身份解析与配置读取，保留原content_digest/source_fingerprints/文件SHA及配置路径身份；只供旧侧替换/恢复使用。
- 新基线从旧语义显式冻结为当前实现并重新双引擎验证；原定义/原验证不改，不直接把旧摘要改成当前摘要。
- 普通配置、signal、decision/evaluate、execution、新候选/新配置仍严格当前校验。历史context不能跟模型进入执行。
- 错误回退保持PAUSED；精确已核abort边可以再次申请升级，失败版本保留；没有重复配资。
- fingerprint分级中的数量/费用/执行文件改为dual_role，不能按文件名advisory免检；开关仍False。
- 两个新接线模块纳入准入源码身份；以后改动它们会使旧协议报code_changed，不能沿用旧资格。

真实原件只读inspect现已成功；普通执行验证仍报strategy_algorithm_source_mismatch。Grok仓private-identifier-017原定义、[私有金额省略]现金与0成交未改变。本轮不把隔离替换成功当作正式仓已升级。

## B/C：真实复算与页面

复用既有因子记分卡、冻结strategy_spec、成对增量、现有准入和HQA假设卡v2；不新增研究团队或第二套研究系统。
因子预测/分组/跨年/重复信息、完整组合收益、准入、启用、信号、成交、估值分别展示。
无价量表达能力的原假设保留原公式和具体字段需求，0可执行plans；旧v1不编造原卡。
页面与CLI/show/sync读取同一原件验证链，损坏文件不能继续投影ready。

既有DD63以原冻结Futu行情在dd63-current-v4隔离根复算，未经mock；两侧Platform/Qlib一致。
1/5/21日RankIC分别-0.006079、-0.001964、0.003745；9个年份单独描述，均不当作单因子交易收益。
指定组合Sharpe 0.833536→0.810901，增量-0.022635，未达原+0.05；两侧DSR失败。
v2基线缺review/data/consumer资格，增强侧增量未过；T0/0资金。
因子卡partial仍保留通用边际槽缺sleeve_returns与行业字段缺项；指定组合增量另已完成，不能混成同一指标。
处置为归档本固定假设，不裁定整篇论文无效。源码/准入身份前后一致，原正式job/价格字节未变。

隔离真实页面已检查原组合/增强两卡、默认股票池/权重说明、指标和归档原因；原组合publish_entry=false所以保留旧draft，但旁注明确本轮对照已完成且拒绝。
源码新增材料等待区已接原jobs：非价量原卡0计划，独立显示数据需求，不伪造策略。正式v2卡自然采用尚未发生。
四次隔离过程包括初始化失败、代码变化拒绝、长曲线完整/抽稀视图误比对及修复；失败不删除，最终只认v4。
完整细节见[evidence README（local artifact not published）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。

## 已完成的相关检查

| 检查 | 实际输出 |
|---|---|
| 开工指定最小入口 | exit0，[100%]；项目与命令两次-q未打印summary，未冒报全套 |
| 旧目标5个新增回归 | 修复前5 failed，修复后5 passed |
| 第一批核心链 | 128 passed in 137.32s |
| 最终替换/指纹聚焦 | 52 passed in 4.57s |
| 新接线纳入源码身份 | 修复前2 failed；补齐后准入/消费者39 passed in 10.60s |
| 研究接线/原intake/成对比较 | 114项，0失败/0错误/0跳过，8.405s |
| 页面后端runtime/library | 32 passed，1项既有Starlette弃用warning |
| 最终前端4文件 | 35 passed；类型检查和改动ESLint通过 |
| Python改动Ruff / diff | 退出0 |
| 部署镜像生产build | 退出0；成功后才重载前后端 |

独立复核覆盖旧context不越界、故障后abort/再次升级、伪造暂停标记拒绝、源/价格/指标身份及原卡合同。真实市场结果不使用mock；人工隔离用例已明确标注。

## 云端自然采用

Computer Use已看到新提示词保存后的11:00 ATR14自然回传，job/evaluation/quality_rejected与本地一致；明确部分指标通过不概括整体通过。11:07 REALVOL21自然投递，11:09本地拒绝。本轮没有发团队消息、重建/暂停例程或覆盖提示词。
这只证明一条后续自然回传采用分阶段口径；未证明完整35条record SHA全量云端对账，也未证明18:15新日结自然完成。

## 本地部署与正式页面

- Platform本地提交/部署镜像均为 `4a267d44ce5e5ab4ef3295da7c5eee5654e5efb6`；HQA本轮仅文档/evidence，未另部署HQA代码。
- 11:32:29只读队列无queued/running；随后本地fetch/ff镜像，原两个生成CSV和policy SHA逐字保留。
- 生产构建退出0；BUILD_ID `HlR7mu6MAAZ2SlwTHOX9R`。已有.next保留于本轮本地备份，不推远端。
- 使用现有install_agent_v02_stack_launchagents.sh只重载backend/frontend。macOS bootstrap EIO由脚本既有有限重试后成功，退出0；未触发研究/模拟日历。
- 新后端PID45769 / 前端PID45867；新进程实际GET含runtime_status，证明新增读模块已加载，不仅依据磁盘HEAD。
- 正式`/zh/paper-trading`→展开“策略仓”→“正式模拟策略”→`private-identifier-017`：显示“已启用·信号受阻”“因版本失配未生成信号”“0笔已提交成交·0个成交日”“纯现金”。另一个真实仓仍显示7笔/4成交日。下方改为“执行队列状态”，不再把队列空叫运行正常。
- 该页仍有既有“部分资料暂时无法读取”提示（旧配置不能通过当前实现检查）；不是整站全绿。当前阻断和零成交可见。页证据paper-after.txt/png。
- 发布前后账户ID/现金/预留/持仓数量与成本/挂单/安全开关/经济更新时间一致；无资金或交易动作。

## 发布窗口中的自然新作业

STREV21 `intake-2b88cfc117a112d69733163d` 11:32:32自然入队，位于队列检查之后、源码更新之间。
它保留旧冻结协议和无research_design的原材料，11:35:39质检拒绝；新worker已真实生成因子卡，但两侧v2因`admission_v2_code_changed`为not_evaluated/T0/0资金。
该自然记录不能当成本轮新协议完整采用成功；没有改冻结摘要、重新投递或删除失败。后续新作业需自然冻结当前协议。
11:40最终只读sync：正式账36项=1历史完成/35质检拒绝，依截点更新，不当固定验收数量。

## 保留的边界

- 原Grok仓当前版本资格及真实替换未完成，继续明确阻断；自然信号/成交未发生就不补造。
- 当前源码/新日期窗口完整500组资格与正式激活没有借用旧结果；正式资金权威维持关闭。
- OSAP股票级原始面板与3–5原特征仍缺，价量DD63复算不能冲抵。
- 因子多重性、cluster统计、行业中性以及整个方向预算收敛仍按原验收单列，单份组合失败不能宣布整篇论文无效。

证据目录：[research-continuation-20260923（local artifact not published）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)；断点：[PROGRESS](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/handoffs/2026-09-23-research-continuation/PROGRESS.md)、[BLOCKED](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/handoffs/2026-09-23-research-continuation/BLOCKED.md)。

## 文件与验收产物

产品变更30个文件，完整列表见[changed-files.txt（local artifact not published）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。
核心为execution/strategy_replacement.py及旧配置读取、research/fingerprint_grading.py、admission_v2.py、external_intake.py、intake_evaluation.py；两个新增薄模块分别连接已有因子评价和只读模拟状态。
前端为StrategyLibraryPanel/IntakeResearchEvidence/PaperRuntimeEvidence及两张模拟面板；API只扩既有GET和响应字段，未增加资金动作。

- [正式模拟页截图（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)
- [真实隔离研究指标/结论截图（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)
- [本地发布记录（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)
- [经济字段比较（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)
- [最终DD63机器摘要（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

验收使用独立受控浏览器标签页；正式模拟页与隔离研究页已完成截图和DOM核验。随后额外尝试正式STREV21深链时浏览器连接已不可用（可用列表为空），未伪称该额外页面也验收成功；其终态与新因子卡另有正式只读文件/CLI证据。
仅有浏览器扩展自身console warnings，未把它们当产品通过/失败指标。
临时3003/8767验收服务已停止；测试OpenAPI临时文件已清理。失败原件、真实行情与可复现材料保留；大宗本地产物及构建恢复包由LOCAL-ONLY-MANIFEST登记，不自动入Git。
