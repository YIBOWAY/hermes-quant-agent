import json
from urllib.error import HTTPError

import pytest

from hqa import hermes_official_update as updater


@pytest.fixture
def isolated_updater(tmp_path, monkeypatch):
    monkeypatch.setattr(updater, 'STATE', tmp_path)
    monkeypatch.setattr(updater, 'CONTEXT', {
        'action': 'auto', 'stage': 'candidate_validation', 'unit': 'project',
        'release': {'tag': 'v2026.9.24'}, 'log': '/private/update/build.log',
    }, raising=False)
    messages = []
    monkeypatch.setattr(updater, 'notify', messages.append)
    return tmp_path, messages


def fail_once(monkeypatch, error):
    def failure():
        raise error
    monkeypatch.setattr(updater, 'main', failure)
    with pytest.raises(SystemExit):
        updater.entrypoint()


def test_same_failure_does_not_send_two_os_notifications(isolated_updater, monkeypatch):
    path, messages = isolated_updater
    fail_once(monkeypatch, RuntimeError('command_failed:python'))
    fail_once(monkeypatch, RuntimeError('command_failed:python'))
    assert len(messages) == 1
    assert '源码冲突' not in messages[0]
    report = json.loads((path / 'last-failure.json').read_text())
    assert report['stage'] == 'candidate_validation'
    assert report['attempts'] == 2
    assert json.loads((path / 'last-check.json').read_text())['status'] == 'failed'


def test_interleaved_network_error_does_not_renotify_old_failure(isolated_updater, monkeypatch):
    _, messages = isolated_updater
    fail_once(monkeypatch, RuntimeError('command_failed:python'))
    updater.CONTEXT['stage'] = 'release_lookup'
    fail_once(monkeypatch, HTTPError('https://example.invalid/private?secret=DO_NOT_LOG', 503,
                                   'DO_NOT_LOG', {}, None))
    updater.CONTEXT['stage'] = 'candidate_validation'
    fail_once(monkeypatch, RuntimeError('command_failed:python'))
    assert len(messages) == 2
    assert 'DO_NOT_LOG' not in repr(messages)


def test_automatic_retry_gate_blocks_same_release_but_not_new_release(isolated_updater, monkeypatch):
    fail_once(monkeypatch, RuntimeError('command_failed:python'))
    assert updater.retry_gate({'tag': 'v2026.9.24'})['reason'] == 'validation_failed'
    assert updater.retry_gate({'tag': 'v2026.10.1'}) is None


def test_network_failure_has_backoff_not_permanent_block(isolated_updater, monkeypatch):
    path, _ = isolated_updater
    updater.CONTEXT['stage'] = 'release_lookup'
    fail_once(monkeypatch, HTTPError('https://example.invalid', 503, 'unavailable', {}, None))
    report = json.loads((path / 'last-failure.json').read_text())
    assert report['retryable'] is True
    assert report['next_retry_at'] > report['last_seen']
    assert updater.retry_gate(None, stage='release_lookup') is not None
    monkeypatch.setattr(updater.time, 'time', lambda: report['next_retry_at'] + 1)
    assert updater.retry_gate(None, stage='release_lookup') is None


def test_removed_supplementary_test_does_not_disable_real_run_suite(tmp_path):
    suite = tmp_path / 'tests/gateway/test_api_server_runs.py'
    suite.parent.mkdir(parents=True)
    suite.write_text('def test_run_protocol(): pass\n')
    assert updater.candidate_test_files(tmp_path) == ['tests/gateway/test_api_server_runs.py']
    suite.unlink()
    with pytest.raises(RuntimeError):
        updater.candidate_test_files(tmp_path)


@pytest.mark.parametrize('action', ['check', 'health'])
def test_read_only_checks_do_not_send_update_failure_notifications(isolated_updater, monkeypatch, action):
    _, messages = isolated_updater
    updater.CONTEXT['action'] = action
    fail_once(monkeypatch, RuntimeError('command_failed:python'))
    assert messages == []


@pytest.mark.parametrize('stage', ['candidate_validation', 'release_lookup'])
def test_scheduled_entrypoint_defers_known_failure_before_prepare(isolated_updater, monkeypatch, stage):
    path, messages = isolated_updater
    updater.CONTEXT['stage'] = stage
    error = (HTTPError('https://example.invalid', 503, 'unavailable', {}, None)
             if stage == 'release_lookup' else RuntimeError('command_failed:python'))
    updater.record_failure(error)
    (path / 'installation.json').write_text(json.dumps({
        'units': {'project': {'release': 'v1', 'version': '0.21.4', 'installed_commit_time': 0}},
        'desktop_bundle_version': '0.17.6',
    }))
    monkeypatch.setattr('sys.argv', ['updater', 'auto'])
    monkeypatch.setattr(updater, 'observe_installation', lambda manifest: None)

    def release():
        assert stage != 'release_lookup', 'cooldown must prevent a repeated network request'
        return {'tag': 'v2026.9.24', 'published_at': '2026-09-24T00:00:00Z'}

    def forbidden_prepare(*args, **kwargs):
        pytest.fail('a known blocked failure must not rebuild or install')

    monkeypatch.setattr(updater, 'recent_release', release)
    monkeypatch.setattr(updater, 'prepare', forbidden_prepare)
    updater.entrypoint()
    updater.entrypoint()
    assert len(messages) == 1
    report = json.loads((path / 'last-check.json').read_text())
    assert report['status'] == ('deferred' if stage == 'release_lookup' else 'blocked')
