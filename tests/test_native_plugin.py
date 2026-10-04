import importlib.util
import json
from pathlib import Path
import sqlite3

import pytest


@pytest.fixture
def plugin():
    path = Path(__file__).resolve().parents[1] / 'plugins/hermes-quant/__init__.py'
    spec = importlib.util.spec_from_file_location('quant_plugin_test', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_missing_native_identity_never_launches_research(plugin, monkeypatch, tmp_path):
    monkeypatch.setenv('HQA_NATIVE_RECEIPTS', str(tmp_path / 'absent.db'))
    monkeypatch.setattr(plugin, '_run', lambda *a, **kw: pytest.fail('must not spawn'))
    assert json.loads(plugin.quant_research({'note': 'x'}))['ok'] is False


def test_binding_comes_from_journal_not_model_arguments(plugin, monkeypatch, tmp_path):
    path = tmp_path / 'requests.db'
    with sqlite3.connect(path) as db:
        db.execute('CREATE TABLE requests(session_id TEXT, run_id TEXT, metadata TEXT, terminal TEXT)')
        db.execute('INSERT INTO requests VALUES(?,?,?,NULL)',
                   ('web_real', 'run_real', json.dumps({'command_id': 'cmd_real', 'platform_session_id': 'ps_real'})))
    monkeypatch.setenv('HQA_NATIVE_RECEIPTS', str(path))
    captured = []
    monkeypatch.setattr(plugin, '_run', lambda argv, **kw: captured.append(kw) or '{}')
    plugin.quant_research({'note': 'test', 'formula': '$close', 'universe': ['AAPL'],
                           'run_id': 'forged', 'session_id': 'forged'}, task_id='web_real')
    assert captured[0]['env']['HERMES_PLATFORM_RUN_ID'] == 'run_real'
    assert captured[0]['env']['HERMES_PLATFORM_COMMAND_ID'] == 'cmd_real'
    assert captured[0]['body']['status'] == 'material_ready'


def test_registration_has_no_core_patches(plugin):
    class Context:
        rows = []
        def register_tool(self, **kwargs):
            self.rows.append(kwargs)
    ctx = Context()
    plugin.register(ctx)
    assert {row['name'] for row in ctx.rows} == {'quant_account', 'quant_research', 'quant_research_status'}
