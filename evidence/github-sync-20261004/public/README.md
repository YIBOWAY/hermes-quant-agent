# 2026-10-04 E2E与修复证据公开包

本包是本地验收材料的独立公开副本。初始验收未通过，147个场景原状态保持；随后九类问题完成有范围修复与复验。公开材料不能替代未发布的真实业务原件，也不构成alpha或所有功能分支全通过的结论。

- [公开中文验收报告](../../../docs/audits/2026-10-04-browser-e2e-and-grok.md)
- [147项初始矩阵](../../e2e-browser-grok-20261004/CASE_MATRIX.md)、[矩阵JSON](../../e2e-browser-grok-20261004/case-matrix.json)、[后续修复对应表](repair-map.json)
- [修复与本地发布证据](../../e2e-repair-options-20261004/README.md)
- [64个实际公开证据文件](evidence-index.md)
- [原件SHA与公开副本SHA](selected-copy-provenance.json)
- [未发布原件的opaqueID/摘要/大小](local-originals-manifest.json)

64个选中文件包含原失败与修后日志、JUnit、独立评审、聚合状态摘要及四张已查看截图。真实会话正文、账户/PG快照、云桌面/私有附件、浏览器trace和密钥没有公开。安全目录和密钥也不进入公开哈希索引。

本地机器绝对路径已归一化，真实长会话/运行ID在文本副本中作不可逆短标签，原件未修改。文件中提及的本地历史SHA仅表示当时验收身份；源码链接使用两仓[HQA main](https://github.com/YIBOWAY/hermes-quant-agent/tree/main)与[Platform main](https://github.com/YIBOWAY/ai-quant-platform/tree/main)，不把未推送的本地开发提交伪装成远端可访问历史。

测试统计分组可能重叠，不能相加。正确拒绝、synthetic流程、实际公开行情查询、正式账户相等摘要和自然周期分别记录。后续自然采用、独立未见留出、完整期权策略账本等仍保持原验收边界。
