# 2026-09-20 公开价量替代试点

当前主人确认没有OSAP/WRDS数据并要求寻找办法。以下为向自有研究Bot发送的有限任务；不是原OSAP财务因子验收的替代通过，也不授权模拟盘。

主人确认没有OSAP离线面板/WRDS，要求继续找办法。启动一个与原PILOT分离的有限公开价量试点 HQA-PUBLIC-PRICE-20260920，原Mom12m/Accruals/AssetGrowth研究未完成状态保留。先只准备三张v2假设卡（9字段）和冻结协议，不调用模型寻找最优参数，不submit、不挂仓、不恢复旧持续研究。窗口固定2016-01..2024-12，股票池用本机assembled-v4当时S&P成员，价量由本机Futu/Tiingo单标的整段单源提供，不是CRSP数据。三条固定：1 Mom12m高值优先 = close_month[t-1]/close_month[t-12]-1，11个月跳过t；2 STreversal低最近1月收益优先，得分=-(close[t]/close[t-1]-1)；3 generic_monthly_realized_volatility，得分=-决策月t全部日收益std(ddof=1)，至少15条且该月交易日/首日前收盘完整，不额外lag一月。标签为月末t决策后t+1首个交易日开盘至t+2首个交易日开盘；明确与CRSP月末总收益/OSAP原版的差异。来源Mom12m.py/STreversal.py在github.com/OpenSourceAP/CrossSection/master/Signals/pyCode/Predictors；RealizedVol只通用定义，不声称原版代码已复现。缺数据不填0；分组先由signals决定，缺未来价格不重新挑股；全部失败和覆盖留下。先冻结卡/规则，等待我给真实数据包路径后再独立复算IC/5分层/NW t并交付新包。请输出实际模型身份可验证情况，未知不要声称grok4.6xhigh。
