"""Project-owned macOS schedules; no Hermes process, model, or catch-up.

Each job has its own launchd calendar and per-job lock. The current-minute
check intentionally skips launchd's wake-from-sleep catch-up invocations.
"""
from __future__ import annotations

import argparse
from datetime import datetime
import fcntl
import itertools
import json
import os
from pathlib import Path
import plistlib
import shutil
import sqlite3
import subprocess
from zoneinfo import ZoneInfo


def values(expression, minimum, maximum):
    result = set()
    for part in expression.split(','):
        base, _, step = part.partition('/')
        stride = int(step) if step else 1
        if stride <= 0:
            raise ValueError('invalid cron step')
        if base == '*':
            low, high = minimum, maximum
        elif '-' in base:
            low, high = map(int, base.split('-'))
        else:
            low = high = int(base)
        if low < minimum or high > maximum or low > high:
            raise ValueError('invalid cron field')
        result.update(range(low, high + 1, stride))
    return sorted(result)


def calendar(expression):
    minute, hour, day, month, weekday = expression.split()
    # These migrated jobs never restrict day/month. Do not silently implement
    # cron's day-of-month OR weekday semantics as launchd's AND semantics.
    if day != '*' or month != '*':
        raise ValueError('unsupported calendar: day/month must be unrestricted')
    fields = {'Minute': values(minute, 0, 59)}
    if hour != '*':
        fields['Hour'] = values(hour, 0, 23)
    if weekday != '*':
        fields['Weekday'] = sorted({d % 7 for d in values(weekday, 0, 7)})
    return [dict(zip(fields, combination)) for combination in itertools.product(*fields.values())]


def matches(expression, now):
    actual = {'Minute': now.minute, 'Hour': now.hour, 'Weekday': (now.weekday() + 1) % 7}
    return any(all(actual[key] == value for key, value in item.items()) for item in calendar(expression))


def install(jobs_file: Path, state: Path, root: Path):
    jobs = json.loads(jobs_file.read_text())['jobs']
    selected = [j for j in jobs if j.get('enabled') and j.get('no_agent') and j['name'].startswith('hqa-')]
    state.mkdir(mode=0o700, parents=True, exist_ok=True)
    scripts = jobs_file.parent.parent / 'scripts'
    manifest = {}
    for job in selected:
        script = scripts / job['script']
        if not script.is_file() or script.parent != scripts or job.get('fire_claim'):
            raise ValueError('job script missing or job currently claimed: ' + job['name'])
        calendar(job['schedule']['expr'])
        manifest[job['name']] = {'id': job['id'], 'script': str(script),
                               'expression': job['schedule']['expr'], 'workdir': job.get('workdir') or str(root),
                               'next_run_before_migration': job.get('next_run_at')}
    if not manifest:
        raise ValueError('no enabled no-agent jobs to migrate')
    # Prepare only. The operator pauses these exact IDs in the old scheduler
    # before bootstrapping the generated plists; install never runs a job.
    (state / 'jobs.json').write_text(json.dumps(manifest, indent=2) + '\n')
    for name, job in manifest.items():
        label = 'com.aiquant.business.' + name
        plist = {'Label': label, 'ProgramArguments': [str(root / '.venv/bin/python'), '-m',
                 'hqa.business_schedule', 'run', '--state', str(state), '--name', name],
                 'WorkingDirectory': str(root), 'StartCalendarInterval': calendar(job['expression']),
                 'RunAtLoad': False, 'ProcessType': 'Background',
                 'EnvironmentVariables': {'PATH': '/opt/homebrew/bin:/Users/sunyibo/.local/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin',
                                         'HERMES_HOME': str(jobs_file.parent.parent)},
                 'StandardOutPath': str(state / (name + '.out.log')),
                 'StandardErrorPath': str(state / (name + '.err.log'))}
        (state / (label + '.plist')).write_bytes(plistlib.dumps(plist))
    print(json.dumps({'prepared': len(manifest), 'state': str(state), 'loaded': False}))


def run(state: Path, name: str):
    job = json.loads((state / 'jobs.json').read_text())[name]
    now = datetime.now(ZoneInfo('Asia/Shanghai'))
    if not matches(job['expression'], now):
        print('skipped: missed calendar minute; no catch-up')
        return
    with (state / (name + '.lock')).open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            print('skipped: previous invocation is running')
            return
        with sqlite3.connect(state / 'executions.sqlite3') as db:
            db.execute('CREATE TABLE IF NOT EXISTS executions(name TEXT, slot TEXT, status TEXT, exit_code INTEGER, PRIMARY KEY(name,slot))')
            slot = now.strftime('%Y-%m-%dT%H:%M%z')
            try:
                db.execute('INSERT INTO executions VALUES(?,?,?,NULL)', (name, slot, 'started'))
                db.commit()
            except sqlite3.IntegrityError:
                print('skipped: this calendar occurrence was already claimed')
                return
            result = subprocess.run(['/bin/bash', job['script']], cwd=job['workdir'], check=False)
            db.execute('UPDATE executions SET status=?,exit_code=? WHERE name=? AND slot=?',
                       ('ok' if result.returncode == 0 else 'failed', result.returncode, name, slot))
        raise SystemExit(result.returncode)


def activate(state: Path, legacy_root: Path):
    manifest = json.loads((state / 'jobs.json').read_text())
    if (state / 'activation.json').exists():
        raise ValueError('already activated; inspect the existing receipt')
    # Use the legacy scheduler's own cross-process lock and fire-claim guard.
    paused = subprocess.run([str(legacy_root / '.venv/bin/python'), '-c',
        'import json,sys; from cron.jobs import pause_job; '
        'print(json.dumps([pause_job(i, reason="migrated_to_platform_launchd") for i in json.loads(sys.stdin.read())]))'],
        input=json.dumps([j['id'] for j in manifest.values()]), cwd=legacy_root,
        env={**os.environ, 'HERMES_HOME': str(Path.home() / '.hermes')},
        text=True, capture_output=True, check=True)
    rows = json.loads(paused.stdout)
    if len(rows) != len(manifest) or any(not row or row.get('enabled') or row.get('fire_claim') for row in rows):
        raise RuntimeError('old scheduler not quiescent; new schedules not loaded')
    agents = Path.home() / 'Library/LaunchAgents'
    loaded = []
    try:
        for name in manifest:
            label = 'com.aiquant.business.' + name
            destination = agents / (label + '.plist')
            if destination.exists():
                raise ValueError('existing LaunchAgent requires review: ' + label)
            shutil.copy2(state / destination.name, destination)
            subprocess.run(['launchctl', 'bootstrap', f'gui/{os.getuid()}', str(destination)], check=True)
            loaded.append(label)
    except Exception:
        # No catch-up or automatic replay. Persist the exact boundary so an
        # operator can resume safely, rather than guessing whether a job fired.
        (state / 'activation-incomplete.json').write_text(json.dumps({'loaded': loaded, 'old_paused': True}))
        raise
    (state / 'activation.json').write_text(json.dumps({'loaded': loaded, 'old_paused': True,
        'at': datetime.now(ZoneInfo('Asia/Shanghai')).isoformat(), 'manual_runs': 0}, indent=2))
    print(json.dumps({'loaded': len(loaded), 'old_paused': True, 'manual_runs': 0}))


def main():
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('prepare', 'activate', 'run'))
    parser.add_argument('--state', type=Path, required=True)
    parser.add_argument('--jobs', type=Path)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--name')
    parser.add_argument('--legacy-root', type=Path)
    args = parser.parse_args()
    if args.action == 'prepare':
        install(args.jobs, args.state, args.root)
    elif args.action == 'activate':
        activate(args.state, args.legacy_root)
    else:
        run(args.state, args.name)


if __name__ == '__main__':
    main()
