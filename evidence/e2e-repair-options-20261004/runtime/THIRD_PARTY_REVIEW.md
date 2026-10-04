# 第三方意见复核（公开派生版）

此版本公开结论和验证边界，不公开原始账户、数据库、云端私有文件或完整运行配置。

| 议题 | 复核结论与限制 |
|---|---|
| 源码与运行分叉 | 本轮查明正式服务来自部署镜像；旧隔离预览不是现行服务。源码图分叉本身不证明混用。 |
| 旧研究入口 | 历史入口与现役同聊/专用intake分开核对；未因旧审计重开已退役路径。 |
| 滚动验证 | 已有训练、验证、测试与隔离安排；完整独立未见留出仍未证明。双引擎一致不等于alpha。 |
| IV历史 | 当前按标的、ATM30 measure、交易session去重，再取最近252个session；不足30日保持积累中。 |
| 日程 | 旧Hermes options cron已迁往LaunchAgent；未为通过验收重复启用双调度。 |
| 期权收益 | 报价年化、执行价、成本、期权负债及指派需区分；本次工程修复未完成整套收益账本。 |

可公开的[源码交叉核验](source-crosscheck.json)、[intake聚合摘要](intake-sync-summary.json)及[独立发布评审](../review/final-local-release-review.json)随本快照提供。原始复核资料仅以[opaqueID和SHA](../../github-sync-20261004/public/local-originals-manifest.json)保留索引。
