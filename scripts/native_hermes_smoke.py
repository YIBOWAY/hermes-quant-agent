"""Bounded, real-model migration check; never creates a formal research job."""
import argparse
import json
from pathlib import Path
import time

import httpx


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--kind', choices=('account', 'development'), required=True)
    args = parser.parse_args()
    home = Path.home() / '.hermes-quant-native'
    client = httpx.Client(base_url='http://127.0.0.1:8652', trust_env=False, timeout=30,
                         headers={'Authorization': 'Bearer ' + (home / 'api.key').read_text().strip()})
    session = 'web_' + ('b' if args.kind == 'account' else 'c') * 40
    response = client.post('/api/sessions', json={'id': session})
    if response.status_code not in (200, 201, 409):
        response.raise_for_status()
    root = '/Users/sunyibo/programs/ai-quant-platform'
    prompt = ('这是官方 Hermes 迁移只读验收。请实际调用 quant_account 工具一次，'
              '简短报告真实模拟账户币种、权益和现金。不调用其他工具，不创建研究或交易。')
    if args.kind == 'development':
        prompt = f'''这是迁移验收，不是正式研究，不登记候选、不启用模拟仓、不运行正式周期。
请作为 coding agent 实际完成以下工作，不要只给建议：
1. 读取 {root}/src/quant_system/backtest/engine.py、models.py、strategy.py 了解真实接口。
2. 仅在 {root}/artifacts/hermes-native-development-20260921 下创建策略脚本和 pytest 测试。
策略固定为 AAPL/MSFT/AMD 的过去20个交易日收益率等权 Top1，非正分数空仓。不要优化参数。
3. 只读使用真实已存历史数据 /Users/sunyibo/programs/Hermes-quant-agent/data/_runtime/agent-v02-work/ai-quant-platform/data/strategy_studies/runs/study-10b60ea40d94441abadb5ccf2b668fb5/prices.parquet 。
以最后300个交易日为观察区间并保留前20日预热，信号用当日收盘，成交由现有引擎安排 next_open，不要重复错移位。
调用项目真实 BacktestEngine、ScoreSignalStrategy，初始现金100000、commission_bps=1、slippage_bps=5。
4. 用 {root}/.venv/bin/python 执行测试和回测，将收益曲线、成交和指标保存到上述专用目录。
至少测试信号只依赖当时及之前价格、空仓规则。不要修改任何已有项目文件、数据库、配置或依赖。
最后报告实际执行命令、测试数量、数据区间、成交数量和输出路径；失败如实说明。输出不是新策略效果证明。
你获准创建此专用目录中的验收代码与输出，使用现有文件工具和 terminal。'''
    response = client.post('/v1/runs', json={'session_id': session, 'input': prompt},
                           headers={'Idempotency-Key': 'migration-' + args.kind + '-20260921-v1'})
    response.raise_for_status()
    run_id = response.json()['run_id']
    print(json.dumps({'run_id': run_id, 'session_id': session}), flush=True)
    previous = None
    for _ in range(240):
        reply = client.get('/v1/runs/' + run_id)
        reply.raise_for_status()
        data = reply.json()
        status = data.get('status')
        if status != previous:
            print(json.dumps({'status': status}), flush=True)
            previous = status
        if status == 'waiting_for_approval':
            print(json.dumps({'approval': data.get('approval')}, ensure_ascii=False), flush=True)
            return
        if status in ('completed', 'failed', 'interrupted', 'cancelled'):
            print(json.dumps(data, ensure_ascii=False), flush=True)
            return
        time.sleep(3)
    raise SystemExit('Run still active; inspect status, do not submit another request')


if __name__ == '__main__':
    main()
