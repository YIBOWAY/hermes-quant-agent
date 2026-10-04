# Grok Bot 夜间投研与接入改进

本次授权窗口：2026-09-10 约01:45至06:00（Asia/Shanghai）。研究、来源核验、公式推导、
材料质检、投递与结果解释由Grok Bot团队完成，Codex通过Computer Use监督并处理实际接入缺陷。
研究交付截至05:54已确认结束；夜间巡查截止06:00，其停止收据见本夜PROGRESS记录。

## 已核实的工作

01:48夜间专项HQA-NIGHT-20260910已送研究总监，七角色完成三份固定提案。
本地policy今日最多3份，实际已用完；没有调参重投或额外提交。三组对照共5个唯一validation，
因为02/03复用了同一基线，不能算6次独立验证。新模拟仓为0。

| 提案 | 年化：基线→增强 | Sharpe：基线→增强 | 回撤：基线→增强 | 增强DSR | 未启用原因 |
| --- | --- | --- | --- | --- | --- |
| Amihud126 | 16.89%→13.30% | 0.930→0.782 | 27.44%→28.79% | 0.913414 | dsr_failed |
| Bali MAX21 | 14.14%→13.11% | 0.819→0.768 | 26.07%→28.35% | 0.910112 | dsr_failed |
| 趋势质量60 | 14.14%→15.05% | 0.819→0.807 | 26.07%→29.98% | 0.927618 | dsr_failed、correlated_duplicate |

回顾窗口2018-01-02至2026-09-08，当前静态24股、月Top5；以上不是未见样本外或前向业绩。
第三份只有年化更高，Sharpe和回撤更差，不能概括为整体改善。Grok已按独立质检修正此表述。

- 01：intake-ee4c886408190030a646fc68；基线validation-dce719d971f1475f9baf9c0b90c9fc2d；增强validation-94eab3ca241c43328910707387278bb1。
- 02：intake-eba64ba964a7d3ae65b0411e；基线validation-ac13717adc0d48b0b698eb1b95db9042；增强validation-bed62bfb08cf481da5a028370445e45e。
- 03：intake-30f96c3fa80a0af5f2915810；复用02基线；增强validation-520673f16aaf4c119b9785030de2296e。

原始及新增诊断的三份show收据在[本夜目录（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)。
Codex逐项核对新增字段前后的results、events、updated_at均未变化；没有重新回测或写旧任务。

## 时间与交付边界

Grok约02:25完成第二阶段原文/代码/公式审计、候选登记与独立质检，并停止等待早报。
02:31至05:16的多次Computer Use检查均因Mac锁屏失败；已通知主人一次，之后安静检查。
05:32界面恢复。本次不能称持续挖掘四小时；锁屏期间没有继续派工或验证新产出。
原临时caffeinate -i只防系统闲置睡眠，不防锁屏；恢复后补临时-d -i至06:00，不改永久安全设置。

05:34首次ZIP已下载并核SHA256：28bdb425fe367d43034e00cb726cd2aba5093859d561e2a93109e6cfbfe8d32c，
347966字节，108个成员。仅解压为资料，未执行包内代码。初稿尚有时间戳预写、机制数粗估和
部分后续建议与既有基线重叠的问题，05:38已交Grok纠正，并要求实际调用已连接的X工具。
最终v2附件与精确计数待本收据后续补记；不将初稿数字当最终独立机制数。

05:41 v2已由Grok完成并再次读取真实capabilities和三份show；本地已下载核SHA256：
10e1b30f3e5a1c4e607d3b282134594ee7cdc71b2b7adf118235c1816728a86c，367734字节，118成员。
CSV实读49行；37 ready、10 gap、2 duplicate是Grok资料分类，非全量编译/回测收据。
非gap公式指纹32个；ready机制族18个是模型的归类判断，不是收益独立性或有效alpha数量。
RealizedVol21/短反转21已被独立质检降为基准对照；隔夜和DolVol仅留为待研究方向。
X已实际检索但未获得可升格原文证据；Reddit 403、隔夜检索429如实保留。

- [Grok v2早报（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)
- [候选CSV（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)
- [完整v2附件（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)
- [Grok问题清单（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)

05:49补充修正已于05:53下载并核验。v2 CSV存在fenced公式抽取遗漏与截断（5条ready为空，
另有隔夜/DolVol错抽）；Grok重新从原卡提取，没有改动正式提案或回测。**最终CSV实读49行，
36 ready、10 gap、3 duplicate，非gap非空公式指纹36个，ready空公式为0。** 该计数覆盖上文
原v2统计；ready仍只是资料候选。Grok也修正了取负会反序、不同窗不能直接认定等价的措辞。
独立质检最终仅保留隔夜方向为待研究优先项，DolVol等降为对照，均未新提交。

- [最终候选CSV（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)，SHA256 d450a5b35ab85c8528358532cb479b52f3726ca1dd47ce7949beb60eddb69a9e。
- [最终语义去重与优先级（本地原件未公开）](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/publication-20261004.md)，SHA256 f6345c63080938d6d5bc62013f8551ad408659d3b0134c5a162bd98d0e4f737a。

Grok首次将最后两份md/csv误发为Markdown图片，界面显示“图片不可用”；经UI指出后，
它改用真实文件附件，最终下载校验成功。此为已在使用中修正的交付方式问题，未关闭自动审核。

## 已实现的最小产品改进

Platform提交d0b66ef0643e309299e2cdc1df022c257b86880c已本地提交并fetch/ff到镜像，
仅external_intake.py和聚焦测试改变。CLI每次调用加载新实现，无需重启其他服务。

1. A004：保留旧status、ok和退出码兼容性，新增outcome。完整回测后因自动质检未过返回
   quality_rejected，不再只让Bot从failed猜是系统崩溃；真实异常归errored。没有放宽自动质检。
2. A005部分：show按原validation SHA256及精确run/definition只读归档，补DSR数值、n_trials、
   阈值与成本标量。缺失或绑定不符返回unavailable；不补零、不重验。Ridge系数、IC时序、
   相关对手和删一因子明细仍是开放项，n_trials不声称等于独立有效试验数。
3. A006：capabilities结构化说明滚动窗口含信号日、Ref/Delta时序、缺失值处理，以及当前
   factor_blend每成分按spec.lookback形成。另一profile研究的max(252,compiled.lookback)
   不能套到该入口。Grok报告中混用两条路径的结论已要求修正。

验证：52个intake聚焦测试通过（含原质量拒绝、真异常不误标、归档hash/identity变动与私有字段不输出）；
新增测试一行超长经修正后ruff与diff-check通过，pre-commit通过。原三个真实作业的只读show
均得到quality_rejected与绑定诊断，统计结果和任务事件不变。没有全仓通过声明、模拟周期、
实盘或远端push。详见[操作指南](https://github.com/YIBOWAY/hermes-quant-agent/blob/main/docs/runbooks/grok-bot-research-team.md)。

Auto-review约01:56的精确拒绝原文仍未知。Grok最终完成写盘与提交，不能据回忆补写原始错误。

## 专项停止

05:54:21总监确认本夜已结束，05:54:23向独立质检与工作群发出停止通知，05:54:26再次
确认不再派工、submit或新研究。原每日18:15日程保留。本夜新增任务止于已完成的三份，
没有为填满时间继续制造回测。Codex只保留截止六点的最后检查与归档；剩余未补齐的诊断
字段不冒充已完成，也不在截止后自动开始新研究。
