# 卖方期权筛选修复（公开派生收据）

此收据公开工程结果与小型对照，完整行情输入、旧快照及API原件留在本地。其大小与SHA见[本地原件索引](../../github-sync-20261004/public/local-originals-manifest.json)。本轮未改变历史报价、推荐generation或IV历史。

同一份1042条SPY冻结输入、DTE10–21、最低毛权利金年化15%的优化前后对照：修前50条低于要求的合约被列为候选；修后980条基础质量失败、62条个人条件或状态不符、0条全部符合，观察项单列。三类互斥且合计1042。不同标的的后续NVDA只读查询返回4条合格，不是随机A/B实验或收益证明。

推荐快照的另一缺陷来自Python3.11/3.12约1e-14的求和差异。稳定求和与窄舍入容差使原20条快照恢复可读；篡改分值、NaN和权重键变化仍拒绝。两个解释器的可复算摘要保留在[3.11结果](python311-roundoff.json)、[3.12结果](python312-roundoff.json)。

- [同输入对照计数](comparison.json)
- [后端回归JUnit](pytest-options.xml)、[前端结果](vitest-results.json)
- [独立评审](../review/options-review.json)、[独立不变量核对](../review/options-independent-invariants.json)
- [修前真实界面](../../e2e-browser-grok-20261004/browser-secondary/22-options-screen-result.jpg)、[修后真实界面](../browser/live/14-final-screener-copy.png)

买一价、每张开平仓费用估计和扣该费用后的权利金年化分别展示，费用未知保持未知。这些数字不覆盖买回成本、期权负债、指派和持股盈亏。本批没有新增期权自动交易或完整策略收益账本。

当前代码入口：[screener.py](https://github.com/YIBOWAY/ai-quant-platform/blob/main/src/quant_system/options/screener.py)。此链接指公开main；本地历史SHA仅是原验收身份，不表示已保留到远端历史。
