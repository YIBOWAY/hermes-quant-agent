# Grok 提案可信度与自然运行复核（2026-09-23）

## 结论

Grok 的“研究 → 投递 → 本地验证 → 回传拒绝”确实在自然运行，但目前不能称为已经产出有效的新投资策略，更不能用任务完成数或估值天数证明实际交易效果。所提供的17项报告不是当前全量，且把论文来源、改编指标、完整组合与准入阶段压缩得过度简单。

本轮核对原始提案、冻结组合、公式实现、正式账本和自然日志，并通过 Computer Use 读取总监、质检与例程界面。统计截点为 **2026-09-23 10:29:55 +08**；之后新任务另算。未重跑回测、调用行情、创建提案、执行恢复、改变账户/准入政策或手工模拟周期。文献抽查覆盖回撤、52周高点、Parkinson原文，不声称全部提案的引用已逐篇独立复现。

## 1. 对所提供报告的更正

| 报告说法 | 本轮证据 |
|---|---|
| DD63今天11:43投递、仍排队 | 实际为09-22 11:43:32创建、11:47:14终态 `quality_rejected`；两组验证已完成，不是程序崩溃或排队卡住 |
| 全量17=1完成+15拒绝+1排队 | 09-21原始sync是17=1完成+16拒绝；33项正式账完整保留原17项，其后新增16项。当前33=1完成+32拒绝、0排队/运行 |
| Parkinson的5个变体是5项研究成果 | 原17份中含5次诊断误投。全部实际尝试仍保留，但不能把提交数量当独立研究数量 |
| 恢复后的首个任务走完整新v2链 | 有 `intake_admission/v2` 对象，但实际 `mode=parallel`、`auto_enable=false`，正式新资金资格未切换 |
| 两仓22/8天可用于观察策略效果 | 这是旧估值范围；最新已存报告截至09-21为23/9估值日。Grok仓一直全现金、0成交，不具备交易效果证据 |

只读 `~/.hermes/scripts/hqa-research-intake.sh sync-report` 截点：

- `generated_at=2026-09-23T02:29:55.484403+00:00`；`content_sha256=213a547ebf87974a734428c205cf2e8b3c2feaeca416203abce3f869e0937dd6`。
- 33项=1 completed /32 quality_rejected；不要据此计算“独立因子成功率”，分母含诊断与不同历史协议。
- 本轮看到新自然投递 VOLTREND `intake-aaf0e476c873cffdcdbdb635`：10:24:36创建，10:27:31拒绝。Sharpe 1.13149→1.02638，低于预声明至少改善0.05；两组相关性0.8074/0.8007也未过0.7。DSR与成本检查通过。
- UI质检对 RSV20/DOLVOL42/VOLTREND 明确写“通过（可送本地验证）”，且说明改编；不能把它误读成收益验证通过。

原始任务路径前缀（下文 `J/`）：
`data/_runtime/agent-v02-work/ai-quant-platform/data/research_intake/jobs/`。
原17项比对原件：`${HOME}/Documents/HQA-PHASE2-20260921-ONLINE/raw/sync-report_LIVE_20260921T070406+0800.stdout.txt`。

## 2. DD63能说明什么、不能说明什么

原件 `J/intake-228ca9964dec6bd6b54d7b38.json`：

```text
(Max($close,63)-$close)/Std($close,63)
```

其含义是“当前价格离近63个交易日最高收盘价有多远，再除以这63个价格的标准差”。**分母不是日收益波动率；它也不是期间最大回撤。** 原提案标题和adaptation_note已明确承认“非全路径MDD”，所以不应把报告的简写反过来指控成提案故意伪造原文复现。

该因子为归一化后离近期高点较远的股票加分；最终按三个因子的合成排名选择股票，不是直接挑DD63最高的5只。原文研究风险度量与时间缩放，不提供“按这个代理买高分股就能获取超额收益”的证据。参见作者的 [Maximum Drawdown](https://www.cs.rpi.edu/~magdon/ps/journal/drawdown_RISK04.pdf) 与 [Brownian motion maximum drawdown](https://work.caltech.edu/pub/Magdon-Ismail2004drawdown.pdf)。

数学反例（仅人工数列，不是真实行情、没有写入业务数据）：

| 63点路径 | DD63分数 | 最大百分比回撤 |
|---|---:|---:|
| `[100,50]+[90]×61` | 1.9178024 | 50% |
| `[50,100]+[90]×61` | 1.9178024 | 10% |
| `[100,50]+[100]×61` | 0 | 50% |

这说明该分数不能区分完整路径中的最大损失。全平盘会产生0/0，外层有效性检查会剔除，不是填成零风险；本轮未发现该处造数。实现见 Platform `d34/qlib_expr.py`、`research/profile_backtests.py` 与 `research/strategy_runtime.py`。

实际被验证的也不是DD63单因子策略，而是默认24股、月度Top5、**20日动量+20日低波动+DD63三者等权排名**的组合。提案明确给 monthly/top5、`symbols=null`、空factor_weights；本地按合同补默认值。它检验的是这一特定组合的增量，不能否定所有回撤策略，也不能拿其收益当DD63天生的收益。

| 已保存结果 | 原组合 | 加DD63 |
|---|---:|---:|
| Sharpe | 0.8335363 | 0.8109010 |
| DSR | 0.8793511 | 0.8691877 |
| DSR阈值 | 0.95 | 0.95 |

Sharpe变化−0.0226353，没有达到预声明+0.05；`intake_increment_objective_not_met` 与两组 `dsr_failed` 均有真实记录。不是因为当时没网才失败。

## 3. 其他提案的可靠性边界

| 对象 | 可以采信 | 不应夸大为 |
|---|---|---|
| 52周高点 | `close/Max(close,252)` 与原研究的接近高点排序思路一致 | 静态24股、月度Top5多头增强组合完整复现论文，或已经改善实际模拟收益 |
| Parkinson正式PARK30 | 负平均对数振幅，偏好窄振幅 | 原始包含平方项的Parkinson方差；省平方项可能改变股票排序 |
| Amihud126→21 | 同类非流动性指标，不同窗口 | 新独立机制；原年均设定的原样复现 |
| 隔夜/日间代理 | 真实OHLC的不同会话收益分量 | 使用开盘后30分钟VWAP、分时交易的原文完整实现 |
| DVOL63 | `2*Mean(max(-r,0),63)`，一阶下行损失均值 | 半方差、下行标准差或市场条件下行beta；原提案自己已承认不是beta |
| RSV20、VOLTREND等 | 有明确公式、方向和本地验证收据 | “名字不同”就证明新增了独立信息或可获利 |

外部原文：[George & Hwang 52-week high](https://onlinelibrary.wiley.com/doi/pdf/10.1111/j.1540-6261.2004.00695.x)、[Parkinson原论文（CME存档）](https://www.cmegroup.com/trading/fx/files/michael_parkinson.pdf)。

旧17项中的5份DIAG，包括平均log(high)、平均log(close)、两种代数等价的平均log(high/low)、平均相对振幅。前两种是名义价格水平，却沿用低波说明，属于实质说明错配；正式PARK30 note已登记为误投诊断。不得删除这些尝试或借重新命名抹掉试验次数。

抽查的32份本地来源状态均为 `submitted_not_independently_fetched`：它们有提交者保存的URL/说明，但平台没有逐篇独立取回原文并验证。这不证明来源虚假，却是“引用可信”与“已独立核实”之间尚未完成的一步。DD63仍是schema v1，不是完整结构化假设卡v2。

前15份恢复后提案全部明确提供strategy_spec并选择月度Top5/rank/top，并不是引擎忽略了它们自定的频率；symbols=null和空权重才由合同补默认24股/等权。12份采用动量+低波基线，另外三份分别为流动性+低波、流动性+动量、动量+反转长期动量代理。问题是研究设计趋同，不能误写成所有提案都是相同组合或技术上不支持其他配置。

52周高点旧账保存的基线/增强Sharpe为0.93597/0.91284，增强版最大回撤略小；因此“completed并挂上仓”也不能解释为所有指标都改善。此处只是旧账复核，不是本轮重做同冻结输入增量检验。

## 4. 模拟仓的实际阻断

正式目录 `.../ai-quant-platform/data/api_runs/paper_strategy_sleeves/sleeves/`：

- `private-identifier-001`：running；4个成交日、7笔fills、4份committed journal，最新09-15 22:35。
- `private-identifier-017`（Grok高点增强版）：running；没有executions、fills或committed journal，没有持仓，现金[私有金额省略]美元。最后09-15信号为空权重。
- 另外4仓stopped。

09-23 06:19:36 +08的自然周期明确记录 `strategy_algorithm_source_mismatch`、stage=signal、`provider_error_codes=[]`、data_unavailable=0。该错误自09-16持续出现。日志为 `.../data/_runtime/logs/d34-paper-cycle.launchd.out.log` 第674行（首次第653行）。这次不能归因为Futu或Longbridge取数。晚间任务ok也不能证明晨间信号恢复。

已有净值文件 `.../data/paper_evaluations/latest.json` 09-22 17:20生成、截至09-21：23估值日，Grok现金仓覆盖9估值日；不是23/9个成交观察日。

修复方向：按当前实现重新取得验证与明确的版本替换收据，再接回自然运行。**不能把旧冻结摘要改成当前摘要来绕过检查，也不能补造错过的成交。** 本轮没有重验或重绑旧仓。

## 5. 正式v2、版本与计划边界

- 正式policy.json自09-15的留痕为暂停自动挂仓、继续研究/投递/验证；文件无admission_mode字段，`parallel`是代码默认投影，不是09-21偷偷修改了该字段。
- 正式 `data/research_intake/admission_v2/recipes.json`、`activation.json` 及目录均不存在。源码 `AUTHORITATIVE_ENABLED=False`。v2对象不等于资金权威；DD63为not_evaluated/T0/capital_authorized=false。
- HQA源 `6b454629` /镜像 `e1205d3c`；Platform源/镜像磁盘 `54819106`。HTTP进程启动时间早于最新磁盘提交，不能凭磁盘HEAD声称常驻进程所有模块都已更新；本轮不重启服务。
- 安装的intake wrapper与周期worker仍绑定原Platform镜像data，Hermes迁移没有把正式研究账迁到主仓。
- 09-22恢复令和W39重封包见[追加收据](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/receipts/2026-09-21-phase2-audit-fixes.md)。W39账建立不等于云端每一项新投递都由该次数账管理；当前开放研究有另一个入口，不混计。

本轮补的是T2.9的原生UI配置核对与结果解释，不代表Phase2全部完成。原OSAP股票收益缺项、当前源码/新窗口的正式v2资格，以及自然模拟交易效果仍分别保留原验收要求。

## 6. 本轮修正与下一步

本地修正续研/日结源稿的过期暂停描述，增加来源/公式/交易方案区别、提交/独立假设区别、parallel/正式准入区别，以及估值/成交区别。通过原生“编辑”入口发送了两次限定范围的配置更新请求，没有请求新研究、立即执行例程或改变准入权限。

保存后退出并重开原例程核验：日结10:34:16回读、正文10段全部匹配；续研10:38:44回读、正文9段全部匹配（不发送本地维护文件头）。日结仍每天18:15、续研仍每15分钟，两者页面均显示“暂停”操作，即当前启用。任务ID由Bot报告分别为 `private-identifier-018` / `private-identifier-019`；界面全文与日程另由本轮实际读取确认，不只依赖Bot一句“已保存”。

证据在 [grok-factor-audit-20260923（local artifact not published）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)：两份settings-readback JSON、截图与prompt-verification.json。**已证明配置保存，不代表新规则已经完成下一次自然日结或长期改善研究质量。** 审查期间看到的自然新提案不归功于本次编辑。

后续优先顺序：

1. 先处理旧Grok仓的实现版本失配，保留原验证与失败记录；恢复自然信号之前不讨论其投资表现。
2. 研究卡须具体说明“为什么高分股应当有更高未来收益”，风险指标有名不等于存在选股溢价；先做因子级评价再看对指定组合的增量。
3. 不把所有方法挤进同一24股/月Top5组合。原方法能落地时使用适合的股票池和调仓；不能落地时明确是新代理假设，并保留所需数据/执行任务。
4. 按现行计划重做当前代码与明确数据范围的资格闭环。不得为提高通过率降低阈值、免除相关检查或开启资金常量。

验证范围：账本逐项核对、确定性公式反例、只读日志、原文抽查、提示词diff和原生UI保存回读。没有业务代码修改，无需重跑全套应用测试；没有删除旧产物或改写历史研究结果。
