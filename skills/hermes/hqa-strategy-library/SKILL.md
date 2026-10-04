---
name: hqa-strategy-library
description: "我的策略与多因子组合：用户要组合已保存公式和注册因子、设置每周/月度调仓、保存研究或回测结果、验证固定策略版本、查询策略状态或明确启用某条模拟策略时使用。"
version: 1.0.0
platforms: [macos]
metadata:
  hermes:
    tags: [quant, multifactor, strategy-library]
    related_skills: [hqa-quant]
---

# 固定策略版本

2026-09-09 持续研究授权：Grok Bot 投研团队的新来源提案经 `hqa-research-intake`
专用入口处理，读取本地 policy 后自动保存、验证、比较，并在 policy 允许且自动质检
通过时启用该流程新建的模拟版本，不重复向主人索要逐条确认。它不需要人工提交因子代码，
不借用旧 same-chat 身份，不批量启用历史候选。以下显式 `enable` 说明适用于此入口之外的
手动策略操作；持续研究由专用 worker 负责，不由模型直接执行账户动作。

工具入口是 `__HERMES_SCRIPTS_DIR__/hqa-strategy-library.sh`。
平台源码/部署根为 `__HQA_PLATFORM_DIR__`；规则以该 checkout 的 `AGENTS.md` 为准。
页面为 [我的策略](http://127.0.0.1:3001/zh/strategy-library)，研究和回测分别在
[策略研究](http://127.0.0.1:3001/zh/research-evaluation?tab=studies) 与
[回测](http://127.0.0.1:3001/zh/backtest)。

## 按请求选择操作

1. **先读事实。** `list` 读已保存策略，`factor-options` 读可用因子，`show ID` 读一个版本。
   只能使用这些收据或原研究/回测记录实际出现的 ID、表达式与 digest；不能根据名称杜撰。
   用户只问状态、解释或比较时止于只读收据，不保存或运行验证。
2. **有保存/研究授权才创建。** `import-study RUN PROFILE` 保存已有 available 单项；
   旧探索使用原始 `origin_run_id`，不绑定后来的行情。`import-backtest RUN` 保存原回测规则。
   `compose` 接收下述标准输入 JSON，组合已观察的注册因子及冻结公式。完成标准是返回具体
   `strategy_id`、`definition_digest` 与 `draft`，不能说已验证、已挂仓或已成交。
3. **验证明确版本。** 有相应研究/验证授权时执行 `validate ID --expected-digest DIGEST`。
   命令同步等待既有服务；长任务保持终端任务可查询，不因等待重复启动。
   按返回的 `status`、`validation.blockers`、双引擎和质量/成本检查如实报告。
   这条工具不是完整 RD-Agent FactorRDLoop，也不会自动调参。
4. **明确要求该策略模拟时才启用。** 先重新 `show ID`，再以当前 digest 执行
   `enable ID --expected-digest DIGEST`。资格、账户与固定 $10,000 分配由领域服务判定。
   `execution_ready=false` 或 `strategy_definition_schedule_unavailable` 必须报告调度尚未接通；
   不绕过检查、不直接写账、不手动运行 paper-cycle。不批量启用，不借用另一条 same-chat
   研究的自动启用授权。只有实际 `sleeve_id` 与运行状态才证明启用，启用本身不代表成交。

## 组合输入

先运行 `factor-options`，将观察到的因子整理为一个 JSON 对象，通过标准输入交给 `compose`。
它与 API `ComposeStrategy` 使用同一严格 schema；`kind` 可省略且只允许 `factor_blend`，
不附加来源散文或未知字段。

```text
__HERMES_SCRIPTS_DIR__/hqa-strategy-library.sh compose <<'JSON'
{
  "title": "明确命名的研究组合",
  "symbols": ["从用户或原记录取得的实际股票代码"],
  "benchmark_symbol": "原规则的实际基准",
  "rebalance": "monthly",
  "top_n": 3,
  "normalization": "rank",
  "max_weight_per_symbol": 0.3,
  "target_gross_exposure": 0.9,
  "min_order_value": 0,
  "factors": [{
    "factor_id": "factor-options实际返回的ID",
    "expression": null,
    "lookback": 21,
    "direction": "higher_is_better",
    "weight": 1
  }]
}
JSON
```

这是字段模板，不是已授权的股票池或可照抄的策略。`rebalance` 可为 daily/weekly/monthly，
`normalization` 可为 rank/zscore。公式因子保留观察到的 `expression` 和对应 ID，
`lookback` 至少覆盖公式所需完整历史；它不改写公式内部参数。

因子 `weight` 是评分贡献，持仓上限是资金比例，两者不能混用。保留用户已给的频率、仓位、
现金规则与各因子窗口；不将未知规则偷偷改成每日 Top1。缺失会实质改变结果的规则时说明缺项。
研究请求允许构造基线时，可明确说明并冻结一个默认研究假说，但不能声称它就是论文原规则。
不支持的类型交由 schema/领域服务拒绝，不能换个近似策略冒充支持。

## 结果与后续研究

CLI 正常输出契约 `hqa.strategy_library/v1`，包含固定版本、状态、精简验证结果和原记录链接。
失败或中断后先 `show`/`list` 核对，不能把超时解释为未执行并盲目重试。
历史评价不自动成为未见样本外；Ridge 对照不会自动替换固定组合或纸面规则。

需要提出新公式时，沿现有受管 Hermes Grok 4.6 / xhigh 研究路径。
具体绑定读 `__HQA_PLATFORM_DIR__/src/quant_system/research/bounded_discovery.py` 与
`__HQA_PLATFORM_DIR__/src/quant_system/research/strategy_study_service.py`；账户与模型入口参照
`__HQA_REPO_DIR__/skills/hermes/hqa-quant/SKILL.md`。本工具不输出密钥、原始行情或模型推理正文，
也不创建服务或增加观察周期。
