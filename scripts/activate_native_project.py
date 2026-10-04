"""Switch only the quant website; personal Desktop installation is untouched."""
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import plistlib
import re
import shutil
import subprocess


def configure_env(env_file, backup, native, link):
    destination = backup / env_file.name
    if not destination.exists():
        shutil.copy2(env_file, destination)
    replacements = {
        'QS_DATA_DIR': str(env_file.parents[2] / 'data'),
        'QS_HERMES_GATEWAY_BASE_URL': 'http://127.0.0.1:8652',
        'QS_HERMES_GATEWAY_API_KEY_FILE': str(native / 'api.key'),
        'QS_HERMES_GATEWAY_RUNTIME_ROOT': str(link),
        'QS_HERMES_GATEWAY_API_CONTRACT': 'official-http-v1',
        'QS_HERMES_GATEWAY_NATIVE_STATE_PATH': str(native / 'project-requests.sqlite3'),
    }
    body = env_file.read_text()
    for key, value in replacements.items():
        body = re.sub(r'^(?:export\s+)?' + key + r'=.*\n?', '', body, flags=re.MULTILINE)
        body += f'\nexport {key}={value!r}\n'
    env_file.write_text(body)


def main():
    os.umask(0o077)
    home = Path.home()
    native = home / '.hermes-quant-native'
    root = Path('/Users/sunyibo/programs/.worktrees/hermes-official-release-3d0bdce9')
    backup = home / '.hermes/hqa-update/backups/native-project-cutover-20260921'
    backup.mkdir(parents=True, exist_ok=False)
    for label in ('com.aiquant.agent-v02-connector', 'com.aiquant.hermes-native'):
        if subprocess.run(['launchctl', 'print', f'gui/{os.getuid()}/{label}'], capture_output=True).returncode == 0:
            raise RuntimeError('service must be stopped: ' + label)
    link = native / 'hermes-agent'
    if link.exists() or link.is_symlink():
        raise RuntimeError('installation link already exists')
    link.symlink_to(root, target_is_directory=True)
    if not (root / 'venv').exists():
        (root / 'venv').symlink_to('.venv', target_is_directory=True)
    plist_path = home / 'Library/LaunchAgents/com.aiquant.hermes-native.plist'
    shutil.copy2(plist_path, backup / plist_path.name)
    plist = plistlib.loads(plist_path.read_bytes())
    plist['ProgramArguments'][0] = str(link / '.venv/bin/python')
    plist['EnvironmentVariables']['HERMES_GATEWAY_LOCK_DIR'] = str(native / 'gateway-locks')
    plist_path.write_bytes(plistlib.dumps(plist))
    env_file = Path('/Users/sunyibo/programs/Hermes-quant-agent/data/_runtime/agent-v02-work/ai-quant-platform/data/_runtime/agent-v0.2-backend.env')
    configure_env(env_file, backup, native, link)
    configure_env(env_file.with_name('agent-v0.2-connector.env'), backup, native, link)
    state = home / '.local/state/hermes-official'
    state.mkdir(parents=True, exist_ok=True)
    manifest = {'schema': 1, 'phase': 'project_only_personal_pending_unlock',
        'migrated_at': datetime.now(timezone.utc).isoformat(), 'units': {'project': {
        'home': str(native), 'link': str(link), 'base_url': 'http://127.0.0.1:8652',
        'service': 'com.aiquant.hermes-native', 'version': '0.21.3', 'release': None,
        'installed_commit_time': int(subprocess.check_output(['git', '-C', str(root), 'show', '-s', '--format=%ct', 'HEAD']))}}}
    (state / 'installation.json').write_text(json.dumps(manifest, indent=2))
    print(json.dumps({'prepared': True, 'personal_unchanged': True, 'backup': str(backup)}))


if __name__ == '__main__':
    main()
