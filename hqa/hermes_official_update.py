"""Release-based installer for two clean official Hermes installations.

No merging, no edits to vendor files, no moving target main. Automatic runs
defer while the Desktop or an Agent is working. Receipts distinguish a staged
release from an installed one. This module never touches the paper scheduler.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import fcntl
import hashlib
import json
import os
from pathlib import Path
import plistlib
import shutil
import re
import sqlite3
import subprocess
import time
import tempfile
import urllib.request
import urllib.error
from zoneinfo import ZoneInfo

STATE = Path.home() / '.local/state/hermes-official'
ORIGIN = 'https://github.com/NousResearch/hermes-agent.git'
EXTRAS = ('dev', 'messaging', 'all', 'edge-tts', 'voice', 'bedrock')
APP = Path('/Applications/Hermes.app')
CONTEXT = {}


def _write_report(path, report):
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    with tempfile.NamedTemporaryFile(mode='w', dir=path.parent, delete=False) as output:
        json.dump(report, output, ensure_ascii=False, indent=2)
        temporary = Path(output.name)
    temporary.replace(path)


def _failure_state():
    path = STATE / 'failure-state.json'
    return json.loads(path.read_text()) if path.exists() else {}


def _updater_revision():
    return hashlib.sha256(Path(__file__).read_bytes()).hexdigest()


def _failure_description(exc):
    stage = CONTEXT.get('stage', 'initialization')
    if isinstance(exc, urllib.error.HTTPError):
        return f'http_{exc.code}', f'更新接口返回 HTTP {exc.code}', True
    if isinstance(exc, (urllib.error.URLError, TimeoutError, subprocess.TimeoutExpired)):
        return 'network_or_timeout', '更新连接失败或等待超时', True
    if stage == 'candidate_validation':
        return 'validation_failed', '新版兼容性检查未通过，尚未安装', False
    if stage == 'source_prepare':
        return 'source_prepare_failed', '新版源码准备失败，尚未安装', True
    if stage == 'installation':
        return 'installation_failed', '安装或恢复检查未完成，需要查看记录', False
    return 'update_step_failed', '更新步骤未完成，需要查看记录', False


def record_failure(exc):
    """Persist before notifying; interleaved errors cannot reset deduplication."""
    STATE.mkdir(parents=True, exist_ok=True, mode=0o700)
    with (STATE / 'failure.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        return _record_failure_locked(exc)


def _record_failure_locked(exc):
    code, message, retryable = _failure_description(exc)
    release = (CONTEXT.get('release') or {}).get('tag')
    revision = _updater_revision()
    identity = [release, CONTEXT.get('unit'), CONTEXT.get('stage'), code, revision]
    fingerprint = hashlib.sha256(json.dumps(identity).encode()).hexdigest()
    issues = _failure_state()
    previous = issues.get(fingerprint, {})
    should_notify = CONTEXT.get('action') in {'auto', 'apply'} and not previous.get('notified')
    now = time.time()
    attempts = previous.get('attempts', 0) + 1
    report = {'status': 'failed', 'error': type(exc).__name__, 'error_code': code,
              'message': message, 'stage': CONTEXT.get('stage', 'initialization'),
              'unit': CONTEXT.get('unit'), 'release': release, 'log': CONTEXT.get('log'),
              'fingerprint': fingerprint, 'updater_revision': revision,
              'first_seen': previous.get('first_seen', now), 'last_seen': now,
              'attempts': attempts, 'retryable': retryable,
              'next_retry_at': now + min(3600 * 2 ** min(attempts - 1, 5), 43200) if retryable else None,
              'notification': ('first_failure' if should_notify else
                               'suppressed_duplicate' if previous.get('notified') else 'not_requested'),
              'notified': bool(previous.get('notified') or should_notify)}
    issues[fingerprint] = report
    issues = dict(sorted(issues.items(), key=lambda item: item[1]['last_seen'])[-128:])
    _write_report(STATE / 'failure-state.json', issues)
    _write_report(STATE / 'last-failure.json', report)
    _write_report(STATE / 'last-check.json', report)
    if CONTEXT.get('receipt_dir'):
        _write_report(Path(CONTEXT['receipt_dir']) / 'failure.json', report)
    if should_notify:
        notify('Hermes：' + message + '。同类失败不再重复提醒；详见更新记录。')
    return report


def retry_gate(release, *, stage=None):
    """Only automatic runs defer; an explicit apply may retry after operator repair."""
    revision = _updater_revision()
    for issue in sorted(_failure_state().values(), key=lambda value: value['last_seen'], reverse=True):
        if issue.get('updater_revision') != revision:
            continue
        if stage is not None:
            if issue.get('stage') != stage:
                continue
        elif issue.get('release') != (release or {}).get('tag'):
            continue
        if not issue['retryable'] or time.time() < issue['next_retry_at']:
            return {'status': 'deferred' if issue['retryable'] else 'blocked',
                    'reason': issue['error_code'], 'next_retry_at': issue['next_retry_at'],
                    'message': issue['message'], 'failure_fingerprint': issue['fingerprint']}
    return None


def candidate_test_files(root):
    # This suite retains the real HTTP submission, duplicate/replay, restart,
    # approval and stop tests. The removed file was supplementary setup tests.
    required = 'tests/gateway/test_api_server_runs.py'
    if not (root / required).is_file():
        raise RuntimeError('required_run_suite_missing')
    supplementary = 'tests/gateway/test_api_server_run_idempotency.py'
    return [required] + ([supplementary] if (root / supplementary).is_file() else [])


def validate_candidate(root, log):
    CONTEXT['stage'] = 'candidate_validation'
    tests = candidate_test_files(root)
    with tempfile.TemporaryDirectory(prefix='hermes-update-tests-') as test_home:
        command([root / '.venv/bin/python', '-m', 'pytest', '-q', *tests], cwd=root, log=log,
                env={**os.environ, 'HERMES_HOME': test_home})


def command(argv, *, cwd=None, env=None, log=None, timeout=1800):
    result = subprocess.run([str(x) for x in argv], cwd=cwd, env=env,
                            stdout=log or subprocess.PIPE, stderr=log or subprocess.PIPE,
                            text=True, timeout=timeout)
    if result.returncode:
        raise RuntimeError('command_failed:' + Path(str(argv[0])).name)
    return result.stdout.strip() if result.stdout else ''


def document(url, token=None):
    headers = {'User-Agent': 'HQA-official-release-updater', 'Accept': 'application/json'}
    if token:
        headers['Authorization'] = 'Bearer ' + token
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({})) if url.startswith('http://127.') else urllib.request.build_opener()
    with opener.open(urllib.request.Request(url, headers=headers), timeout=20) as response:
        return json.load(response)


def recent_release():
    release = document('https://api.github.com/repos/NousResearch/hermes-agent/releases/latest')
    if release.get('draft') or release.get('prerelease'):
        raise ValueError('not a stable release')
    tag = release['tag_name']
    if not tag.startswith('v') or any(ch not in 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._-' for ch in tag):
        raise ValueError('invalid release tag')
    return {'tag': tag, 'published_at': release['published_at'], 'url': release['html_url']}


def available(manifest, release):
    published = datetime.fromisoformat(release['published_at'].replace('Z', '+00:00'))
    return [name for name, unit in manifest['units'].items()
            if unit.get('release') != release['tag'] and published.timestamp() > unit['installed_commit_time']]


def health(unit):
    token = (Path(unit['home']) / 'api.key').read_text().strip()
    return document(unit['base_url'] + '/health/detailed', token)


def busy(unit, name):
    if unit.get('source_modified'):
        return True
    if name == 'personal':
        processes = subprocess.check_output(['ps', '-axo', 'command='], text=True)
        # App closure is user-controlled; do not force-quit an active chat.
        if '/Applications/Hermes.app/Contents/MacOS/' in processes:
            return True
        root = str(Path(unit['link']).resolve())
        if any((root in row or unit['link'] in row) and ('hermes_cli' in row or '/bin/hermes' in row)
               for row in processes.splitlines() if 'proxy start' not in row and 'gateway run' not in row):
            return True
    snapshot = health(unit)
    queues = snapshot.get('readiness', {}).get('checks', {}).get('background_queues', {})
    required = ('active_api_runs', 'active_delegations', 'process_completions')
    if any(type(queues.get(k)) is not int for k in required):
        raise RuntimeError('native_idle_evidence_missing')
    return bool(snapshot.get('active_agents') or any(queues[k] for k in required))


def ensure_venv_alias(root):
    """Desktop expects venv; uv owns .venv. Keep this install-only alias out of Git."""
    alias = root / 'venv'
    if alias.is_symlink():
        if os.readlink(alias) != '.venv':
            raise RuntimeError('unexpected_venv_alias')
    elif alias.exists():
        raise RuntimeError('venv_is_not_managed_alias')
    else:
        alias.symlink_to('.venv', target_is_directory=True)
    exclude = root / '.git/info/exclude'
    existing = exclude.read_text() if exclude.exists() else ''
    if '/venv' not in existing.splitlines():
        exclude.parent.mkdir(parents=True, exist_ok=True)
        exclude.write_text(existing.rstrip() + '\n/venv\n')


def observe_installation(manifest):
    """The owner may have used the official updater; report actual installed code."""
    for unit in manifest['units'].values():
        root = Path(unit['link']).resolve()
        unit['version'] = command([root / '.venv/bin/python', '-c',
            'import importlib.metadata; print(importlib.metadata.version("hermes-agent"))'])
        unit['installed_commit_time'] = int(command(['git', 'show', '-s', '--format=%ct', 'HEAD'], cwd=root))
        unit['source_modified'] = bool(command(['git', 'status', '--porcelain'], cwd=root))
    with (APP / 'Contents/Info.plist').open('rb') as stream:
        manifest['desktop_bundle_version'] = plistlib.load(stream)['CFBundleShortVersionString']


def prepare(unit_name, release, log, *, source_root=None):
    CONTEXT['stage'] = 'source_prepare'
    root = Path('/Users/sunyibo/programs/.worktrees') / ('hermes-' + unit_name + '-' + release['tag'])
    if not root.exists():
        if source_root is not None:
            # Reuse verified local Git objects, but never share mutable files or
            # borrow objects that disappear when the old installation is moved.
            command(['git', 'clone', '--no-hardlinks', source_root, root], log=log)
            command(['git', 'remote', 'set-url', 'origin', ORIGIN], cwd=root, log=log)
            # A local clone copies objects but not the source's remote-tracking
            # refs. Retain the verified cached main tip as a negotiation hint.
            command(['git', 'fetch', source_root,
                     'refs/remotes/origin/main:refs/remotes/origin/main'], cwd=root, log=log)
        else:
            command(['git', 'clone', '--depth', '1', '--branch', release['tag'], ORIGIN, root], log=log)
    if command(['git', 'remote', 'get-url', 'origin'], cwd=root) != ORIGIN:
        raise RuntimeError('candidate_origin_mismatch')
    ensure_venv_alias(root)
    if command(['git', 'status', '--porcelain'], cwd=root):
        raise RuntimeError('candidate_is_dirty')
    # Retry an interrupted download from a clean staging checkout. No reset or
    # merge is used, so owner edits remain a visible blocker instead of loss.
    command(['git', '-c', 'http.version=HTTP/1.1', '-c', 'http.lowSpeedLimit=1024', '-c', 'http.lowSpeedTime=60',
             'fetch', 'origin', 'tag', release['tag']], cwd=root, log=log)
    command(['git', 'checkout', '--detach', release['tag'] + '^{commit}'], cwd=root, log=log)
    if command(['git', 'rev-parse', 'HEAD'], cwd=root) != command(['git', 'rev-parse', release['tag'] + '^{commit}'], cwd=root):
        raise RuntimeError('candidate_tag_mismatch')
    CONTEXT['stage'] = 'dependencies'
    command(['uv', 'sync', '--frozen', *[arg for extra in EXTRAS for arg in ('--extra', extra)]], cwd=root, log=log)
    if unit_name == 'project':
        validate_candidate(root, log)
    else:
        CONTEXT['stage'] = 'desktop_build'
        command(['npm', 'ci', '--no-audit', '--no-fund'], cwd=root, log=log)
        command(['npm', 'run', 'pack', '--workspace=apps/desktop'], cwd=root,
                env={**os.environ, 'CSC_IDENTITY_AUTO_DISCOVERY': 'false'}, log=log)
        app = root / 'apps/desktop/release/mac-arm64/Hermes.app'
        stamp = json.loads((app / 'Contents/Resources/install-stamp.json').read_text())
        if stamp.get('commit') != command(['git', 'rev-parse', 'HEAD'], cwd=root) or stamp.get('dirty') is not False:
            raise RuntimeError('desktop_build_identity_mismatch')
        command(['codesign', '--force', '--deep', '--sign', '-', app], log=log)
        command(['codesign', '--verify', '--deep', '--strict', app], log=log)
    return root


def save_state(home, destination):
    destination.mkdir(parents=True, mode=0o700)
    names = []
    for name in ('config.yaml', '.env', 'auth.json', 'SOUL.md', 'api.key'):
        if (home / name).is_file():
            shutil.copy2(home / name, destination / name)
            (destination / name).chmod(0o600)
            names.append(name)
    for source in home.glob('*.db'):
        with sqlite3.connect(source.resolve().as_uri() + '?mode=ro', uri=True) as original:
            with sqlite3.connect(destination / source.name) as snapshot:
                original.backup(snapshot)
                if snapshot.execute('PRAGMA integrity_check').fetchall() != [('ok',)]:
                    raise RuntimeError('invalid_state_backup')
        (destination / source.name).chmod(0o600)
        names.append(source.name)
    return names


def replace_link(link, target):
    if not link.is_symlink():
        raise RuntimeError('installation_link_is_not_managed')
    staged = link.with_name(link.name + '.next')
    if staged.exists() or staged.is_symlink():
        raise RuntimeError('previous_link_switch_unresolved')
    staged.symlink_to(target, target_is_directory=True)
    staged.replace(link)


def launch(action, label):
    domain = f'gui/{os.getuid()}'
    pid = None
    if action == 'bootout':
        before = command(['launchctl', 'print', domain + '/' + label])
        found = re.search(r'\bpid = (\d+)', before)
        pid = int(found.group(1)) if found else None
    argv = ['launchctl', action, domain + '/' + label] if action == 'bootout' else [
        'launchctl', 'bootstrap', domain, Path.home() / 'Library/LaunchAgents' / (label + '.plist')]
    command(argv)
    if pid:
        deadline = time.monotonic() + 240
        while time.monotonic() < deadline:
            try:
                os.kill(pid, 0)
            except ProcessLookupError:
                return
            time.sleep(1)
        raise RuntimeError('service_exit_not_confirmed:' + label)


def wait_ready(unit, version):
    deadline = time.monotonic() + 240
    while time.monotonic() < deadline:
        try:
            data = health(unit)
            if data['status'] == 'ok' and data['version'] == version:
                token = (Path(unit['home']) / 'api.key').read_text().strip()
                caps = document(unit['base_url'] + '/v1/capabilities', token)['features']
                if all(caps.get(k) is True for k in ('run_submission', 'run_status', 'run_stop', 'session_resources')) and caps['runs_idempotency']['durable'] is True:
                    return
        except Exception:
            pass
        time.sleep(3)
    raise RuntimeError('new_runtime_not_ready')


def install(name, unit, root, release, receipt_dir):
    if busy(unit, name):
        return {'status': 'deferred', 'reason': 'in_use'}
    old = Path(unit['link']).resolve()
    app = APP
    connector_stopped = gateway_stopped = switched = app_moved = False
    snapshot = receipt_dir / name
    try:
        if name == 'project':
            launch('bootout', 'com.aiquant.agent-v02-connector')
            connector_stopped = True
            if busy(unit, name):
                return {'status': 'deferred', 'reason': 'new_work_arrived'}
            launch('bootout', unit['service'])
            gateway_stopped = True
            time.sleep(4)
        elif name == 'personal':
            launch('bootout', unit['service'])
            gateway_stopped = True
        files = save_state(Path(unit['home']), snapshot / 'state')
        (snapshot / 'restore.json').write_text(json.dumps({'old_root': str(old), 'files': files}))
        if name == 'personal':
            app.rename(snapshot / 'Hermes.app')
            app_moved = True
            shutil.copytree(root / 'apps/desktop/release/mac-arm64/Hermes.app', app, symlinks=True)
        replace_link(Path(unit['link']), root)
        switched = True
        version = command([root / '.venv/bin/python', '-c', 'import importlib.metadata; print(importlib.metadata.version("hermes-agent"))'])
        if name in {'project', 'personal'}:
            launch('bootstrap', unit['service'])
            gateway_stopped = False
            wait_ready(unit, version)
        unit.update(release=release['tag'], version=version,
                    installed_commit_time=int(command(['git', 'show', '-s', '--format=%ct', 'HEAD'], cwd=root)))
        return {'status': 'applied', 'version': version, 'release': release['tag'], 'backup': str(snapshot)}
    except Exception:
        # Recover exact stopped-state DB snapshots, not only the Git commit.
        if switched and not gateway_stopped:
            launch('bootout', unit['service'])
            gateway_stopped = True
            time.sleep(4)
        if switched:
            replace_link(Path(unit['link']), old)
            failed = snapshot / 'failed-state'
            failed.mkdir()
            for source in (snapshot / 'state').iterdir():
                if source.name == 'auth.json':
                    # The independent OAuth proxy may have refreshed tokens.
                    # A code rollback must not restore an expired credential.
                    continue
                target = Path(unit['home']) / source.name
                for current in (target, Path(str(target) + '-wal'), Path(str(target) + '-shm')):
                    if current.exists():
                        current.rename(failed / current.name)
                shutil.copy2(source, target)
        if app_moved:
            if app.exists():
                app.rename(snapshot / 'failed-Hermes.app')
            (snapshot / 'Hermes.app').rename(app)
        raise
    finally:
        if gateway_stopped:
            launch('bootstrap', unit['service'])
        if connector_stopped:
            launch('bootstrap', 'com.aiquant.agent-v02-connector')


def main():
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('check', 'apply', 'auto', 'health'))
    args = parser.parse_args()
    CONTEXT.clear()
    CONTEXT.update(action=args.action, stage='initialization', release=None, unit=None, log=None)
    STATE.mkdir(parents=True, exist_ok=True, mode=0o700)
    with (STATE / 'update.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            print(json.dumps({'status': 'deferred', 'reason': 'update_in_progress'}))
            return
        manifest = json.loads((STATE / 'installation.json').read_text())
        if args.action == 'health':
            data = health(manifest['units']['project'])
            print(json.dumps({'status': data['status'], 'version': data['version']}))
            return
        observe_installation(manifest)
        CONTEXT['stage'] = 'release_lookup'
        if args.action == 'auto' and (gate := retry_gate(None, stage='release_lookup')):
            _write_report(STATE / 'last-check.json', gate)
            print(json.dumps(gate, ensure_ascii=False))
            return
        release = recent_release()
        CONTEXT['release'] = release
        pending = available(manifest, release)
        report = {'status': 'update_available' if pending else 'up_to_date', 'latest_release': release,
                  'pending_units': pending, 'installed': {k: v['version'] for k, v in manifest['units'].items()},
                  'desktop_bundle_version': manifest['desktop_bundle_version'],
                  'migration_phase': manifest.get('phase', 'complete')}
        if args.action in {'apply', 'auto'} and manifest.get('phase', 'complete') != 'complete':
            report.update(status='deferred', reason='migration_acceptance_pending')
            print(json.dumps(report, ensure_ascii=False))
            return
        if args.action == 'auto' and pending and (gate := retry_gate(release)):
            report.update(gate)
            _write_report(STATE / 'last-check.json', report)
            print(json.dumps(report, ensure_ascii=False))
            return
        if args.action != 'check' and pending:
            minute = datetime.now(ZoneInfo('Asia/Shanghai')).hour * 60 + datetime.now(ZoneInfo('Asia/Shanghai')).minute
            if 1260 <= minute < 1410:
                report.update(status='deferred', reason='protected_hours')
            else:
                stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
                receipt_dir = STATE / 'receipts' / stamp
                receipt_dir.mkdir(parents=True)
                CONTEXT.update(receipt_dir=str(receipt_dir), log=str(receipt_dir / 'build.log'))
                results = {}
                with (receipt_dir / 'build.log').open('w') as log:
                    for name in pending:
                        CONTEXT.update(unit=name, stage='idle_check')
                        unit = manifest['units'][name]
                        if busy(unit, name):
                            results[name] = {'status': 'deferred', 'reason': 'in_use'}
                            continue
                        root = prepare(name, release, log, source_root=Path(unit['link']).resolve())
                        CONTEXT['stage'] = 'installation'
                        results[name] = install(name, unit, root, release, receipt_dir)
                        (STATE / 'installation.json').write_text(json.dumps(manifest, indent=2))
                observe_installation(manifest)
                (STATE / 'installation.json').write_text(json.dumps(manifest, indent=2))
                report.update(status='applied' if all(v['status'] == 'applied' for v in results.values()) else 'deferred', units=results,
                              installed={k: v['version'] for k, v in manifest['units'].items()},
                              desktop_bundle_version=manifest['desktop_bundle_version'])
                (receipt_dir / 'receipt.json').write_text(json.dumps(report, indent=2))
        (STATE / 'last-check.json').write_text(json.dumps(report, indent=2))
        print(json.dumps(report, ensure_ascii=False))
        if args.action == 'auto' and report['status'] == 'applied':
            notify('Hermes 正式发行版更新完成。版本与恢复点见更新记录。')


def notify(message):
    subprocess.run(['osascript', '-e', 'on run argv\ndisplay notification (item 1 of argv) with title "Hermes 更新"\nend run', message],
                   capture_output=True, check=False)


def entrypoint():
    try:
        main()
    except Exception as exc:
        # Never print exception bodies, provider URLs, credentials or subprocess argv.
        report = record_failure(exc)
        print(json.dumps(report, ensure_ascii=False))
        raise SystemExit(1)


if __name__ == '__main__':
    entrypoint()
