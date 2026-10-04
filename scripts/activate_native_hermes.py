"""One-time, checkpointed installation switch after model and adapter checks.

Call only with the desktop and old/new gateways stopped. Keeps old source,
application and launchd files intact in the migration backup. No paper jobs.
"""
import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import plistlib
import shutil
import subprocess
import secrets

import yaml


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--backup', type=Path, required=True)
    parser.add_argument('--project-root', type=Path, required=True)
    parser.add_argument('--personal-root', type=Path, required=True)
    parser.add_argument('--desktop', type=Path, required=True)
    args = parser.parse_args()
    os.umask(0o077)
    home = Path.home()
    old_root = home / '.hermes/hermes-agent'
    legacy = home / '.hermes/hermes-agent-legacy-20260921'
    native_home = home / '.hermes-quant-native'
    if old_root.is_symlink() or legacy.exists():
        raise RuntimeError('already switched or legacy target exists; inspect checkpoint')
    project_already_migrated = (native_home / 'hermes-agent').is_symlink()
    labels = ('ai.hermes.gateway',) if project_already_migrated else ('ai.hermes.gateway', 'com.aiquant.hermes-native')
    for label in labels:
        if subprocess.run(['launchctl', 'print', f'gui/{os.getuid()}/{label}'], capture_output=True).returncode == 0:
            raise RuntimeError('stop gateway before switching: ' + label)
    processes = subprocess.check_output(['ps', '-axo', 'command='], text=True)
    if '/Applications/Hermes.app/Contents/MacOS/' in processes:
        raise RuntimeError('close Desktop before switching')
    args.backup.mkdir(parents=True, exist_ok=True)
    stamp = {'started_at': datetime.now(timezone.utc).isoformat(), 'steps': []}
    checkpoint = args.backup / 'installation-switch.json'
    def mark(step):
        stamp['steps'].append(step)
        checkpoint.write_text(json.dumps(stamp, indent=2))
    for root in (args.project_root, args.personal_root):
        if not (root / 'venv').exists():
            (root / 'venv').symlink_to('.venv', target_is_directory=True)
    mark('official_interpreters_ready')
    # Extract user-authored skill changes OUTSIDE the official source tree.
    for label, source, target_home in (
        ('personal', old_root, home / '.hermes'),
        ('project', old_root / '.claude/worktrees/v2-integration', native_home),
    ):
        changed = subprocess.check_output(['git', '-C', str(source), 'diff', 'HEAD', '--name-only'], text=True).splitlines()
        skill_dirs = set()
        for name in changed:
            path = Path(name)
            if path.parts[0] in ('skills', 'optional-skills'):
                parent = source / path
                while parent != source and not (parent / 'SKILL.md').exists():
                    parent = parent.parent
                if parent == source:
                    raise RuntimeError('skill root not found')
                skill_dirs.add(parent)
            else:
                destination = target_home / 'user-overrides/vendor-development' / path
                destination.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source / path, destination)
        for source_skill in skill_dirs:
            relative = source_skill.relative_to(source)
            # Optional, never-installed skills remain optional in a user catalog.
            installed = target_home / 'skills' / Path(*relative.parts[1:])
            destination = installed if relative.parts[0] == 'skills' or installed.exists() else target_home / 'user-overrides' / relative
            shutil.copytree(source_skill, destination, dirs_exist_ok=True, ignore=shutil.ignore_patterns('__pycache__'))
        mark(label + '_user_rules_preserved')
    old_root.rename(legacy)
    mark('legacy_source_preserved')
    subprocess.run(['git', '-C', str(legacy), 'worktree', 'repair',
                    str(legacy / '.claude/worktrees/v2-integration')], check=True)
    old_root.symlink_to(args.personal_root, target_is_directory=True)
    if not project_already_migrated:
        (native_home / 'hermes-agent').symlink_to(args.project_root, target_is_directory=True)
    mark('separate_installation_links_ready')
    old_app = Path('/Applications/Hermes.app')
    old_app.rename(args.backup / 'Hermes.app')
    shutil.copytree(args.desktop, old_app, symlinks=True)
    subprocess.run(['codesign', '--force', '--deep', '--sign', '-', str(old_app)], check=True, capture_output=True)
    subprocess.run(['codesign', '--verify', '--deep', '--strict', str(old_app)], check=True, capture_output=True)
    mark('complete_desktop_installed')
    personal_home = home / '.hermes'
    config_path = personal_home / 'config.yaml'
    config = yaml.safe_load(config_path.read_text())
    token = secrets.token_urlsafe(36)
    config.setdefault('gateway', {})['api_server'] = {'enabled': True, 'host': '127.0.0.1', 'port': 8642, 'key': token}
    for key in ('API_SERVER_KEY', 'API_SERVER_DURABLE_RUNS', 'API_SERVER_ENABLED'):
        config.pop(key, None)
    config_path.write_text(yaml.safe_dump(config, allow_unicode=True, sort_keys=False))
    env_path = personal_home / '.env'
    lines = [line for line in env_path.read_text().splitlines()
             if not line.removeprefix('export ').startswith('API_SERVER_')]
    lines += ['API_SERVER_ENABLED=true', 'API_SERVER_HOST=127.0.0.1', 'API_SERVER_PORT=8642', 'API_SERVER_KEY=' + token]
    env_path.write_text('\n'.join(lines) + '\n')
    (personal_home / 'api.key').write_text(token + '\n')
    mark('personal_listener_separated')
    for name, label, data_home, root in (
        ('personal', 'ai.hermes.gateway', home / '.hermes', old_root),
        ('project', 'com.aiquant.hermes-native', native_home, native_home / 'hermes-agent'),
    ):
        if name == 'project' and project_already_migrated:
            continue
        dest = home / 'Library/LaunchAgents' / (label + '.plist')
        shutil.copy2(dest, args.backup / dest.name)
        spec = {'Label': label, 'ProgramArguments': [str(root / '.venv/bin/python'), '-m', 'hermes_cli.main',
                 'gateway', 'run', '--external-supervisor'], 'WorkingDirectory': str(data_home),
                 'EnvironmentVariables': {'HERMES_HOME': str(data_home),
                   'PATH': '/opt/homebrew/bin:/Users/sunyibo/.local/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin'},
                 'RunAtLoad': True, 'KeepAlive': True, 'ThrottleInterval': 30, 'ExitTimeOut': 180,
                 'StandardOutPath': str(data_home / 'gateway.stdout.log'),
                 'StandardErrorPath': str(data_home / 'gateway.stderr.log')}
        dest.write_bytes(plistlib.dumps(spec))
    state = home / '.local/state/hermes-official'
    state.mkdir(parents=True, exist_ok=True)
    manifest_path = state / 'installation.json'
    manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() else {'schema': 1, 'units': {}}
    manifest.update(phase='installed_pending_acceptance', migrated_at=datetime.now(timezone.utc).isoformat())
    for name, root, data_home, port, label in (
        ('personal', args.personal_root, home / '.hermes', 8642, 'ai.hermes.gateway'),
        ('project', args.project_root, native_home, 8652, 'com.aiquant.hermes-native'),
    ):
        if name == 'project' and project_already_migrated:
            continue
        manifest['units'][name] = {'home': str(data_home), 'link': str(data_home / 'hermes-agent'),
            'base_url': 'http://127.0.0.1:' + str(port), 'service': label,
            'version': '0.21.3', 'release': None,
            'installed_commit_time': int(subprocess.check_output(['git', '-C', str(root), 'show', '-s', '--format=%ct', 'HEAD']))}
    manifest_path.write_text(json.dumps(manifest, indent=2))
    mark('manifest_and_services_prepared_not_started')
    print(json.dumps(stamp))


if __name__ == '__main__':
    main()
