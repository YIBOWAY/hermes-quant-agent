"""Official Hermes plugin: tools are external; no monkeypatches or core imports."""
import json
import os
from pathlib import Path
import sqlite3
import subprocess


def _run(argv, *, body=None, env=None, timeout=45):
    result = subprocess.run(argv, input=json.dumps(body) if body is not None else None,
                            text=True, capture_output=True, env=env, timeout=timeout)
    if result.returncode:
        # stderr can contain runtime secrets; keep the failure visible but bounded.
        return json.dumps({'ok': False, 'error': 'project_command_failed',
                           'exit_code': result.returncode, 'output': result.stdout[:16000]})
    return result.stdout[:64000]


def _scripts():
    return Path(os.environ.get('HQA_NATIVE_SCRIPTS', str(Path.home() / '.hermes/scripts')))


def quant_account(args, **kwargs):
    return _run([str(_scripts() / 'hqa-quant-readonly.sh'), 'paper', 'account-show',
                 '--account', 'default', '--format', 'json'])


def quant_research_status(args, **kwargs):
    job_id = args.get('job_id')
    argv = [str(_scripts() / 'hqa-research-intake.sh'), 'show', job_id] if job_id else [
        str(_scripts() / 'hqa-research-intake.sh'), 'list']
    return _run(argv)


def _binding(task_id):
    path = Path(os.environ.get('HQA_NATIVE_RECEIPTS', str(Path.home() / '.hermes-quant-native/project-requests.sqlite3')))
    if not path.is_file() or not isinstance(task_id, str) or not task_id:
        raise ValueError('native_session_binding_unavailable')
    with sqlite3.connect(path.resolve().as_uri() + '?mode=ro', uri=True) as db:
        rows = db.execute('SELECT run_id, metadata FROM requests WHERE session_id=? AND terminal IS NULL',
                          (task_id,)).fetchall()
    if len(rows) != 1 or not rows[0][0]:
        raise ValueError('native_run_binding_not_ready')
    metadata = json.loads(rows[0][1])
    return {'HERMES_PLATFORM_COMMAND_ID': metadata['command_id'],
            'HERMES_PLATFORM_SESSION_ID': metadata['platform_session_id'],
            'HERMES_PLATFORM_MANAGED_SESSION_ID': task_id,
            'HERMES_PLATFORM_RUN_ID': rows[0][0],
            'HERMES_PLATFORM_RESOLVED_SESSION_ID': task_id}


def quant_research(args, *, task_id='', session_id='', **kwargs):
    """Session/Run identity comes from Hermes kwargs + project journal, not args."""
    try:
        binding = _binding(task_id or session_id)
        note, formula, universe = args.get('note', ''), args.get('formula', ''), args.get('universe', [])
        if not isinstance(note, str) or not isinstance(formula, str) or not isinstance(universe, list):
            raise ValueError('invalid material')
        note, formula = note.strip(), formula.strip()
        missing = [key for key, value in (('note', note), ('formula', formula), ('universe', universe)) if not value]
        body = {'contract': 'hqa.chat_research_material/v1',
                'status': 'needs_input' if missing else 'material_ready',
                'note': note, 'formula': formula, 'universe': universe, 'missing_fields': missing}
        return _run([str(_scripts() / 'hqa-paper-research.sh'), 'chat-research'],
                    body=body, env={**os.environ, **binding})
    except (ValueError, KeyError, sqlite3.Error, subprocess.TimeoutExpired):
        return json.dumps({'ok': False, 'error': 'native_research_binding_unavailable',
                           'message': '当前会话尚无已确认的量化任务身份，不创建研究作业。'})


def register(ctx):
    tools = [
        ('quant_account', quant_account, '读取本机 Platform 的真实模拟账户、持仓和现金。', {}),
        ('quant_research_status', quant_research_status, '查询 Grok 外部研究任务的真实状态；省略 job_id 列出已有任务。',
         {'job_id': {'type': 'string'}}),
        ('quant_research', quant_research, '将本次网页对话给出的日线因子材料交给本机研究程序。需要 note、formula 和有序股票池；缺项返回缺项，不创建作业。不要把模型推断当成回测结果。',
         {'note': {'type': 'string'}, 'formula': {'type': 'string'},
          'universe': {'type': 'array', 'items': {'type': 'string'}}}),
    ]
    for name, handler, description, properties in tools:
        ctx.register_tool(name=name, toolset='hermes-quant', handler=handler, description=description,
                          schema={'name': name, 'description': description,
                                  'parameters': {'type': 'object', 'properties': properties,
                                                 'additionalProperties': False}})
