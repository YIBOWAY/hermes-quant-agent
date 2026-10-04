"""Scope the official gateway singleton to the independent quant installation.

Uses Hermes' supported HERMES_GATEWAY_LOCK_DIR, retaining per-installation PID
and host-role locks. Never uses --force or edits vendor source/lock records.
"""
import os
from pathlib import Path
import plistlib
import re
import shutil
import subprocess

os.umask(0o077)
home = Path.home() / '.hermes-quant-native'
label = 'com.aiquant.hermes-native'
if subprocess.run(['launchctl', 'print', f'gui/{os.getuid()}/{label}'], capture_output=True).returncode == 0:
    raise SystemExit('Stop the quant gateway before changing its singleton namespace.')
path = Path.home() / 'Library/LaunchAgents' / (label + '.plist')
data = plistlib.loads(path.read_bytes())
assert data['EnvironmentVariables']['HERMES_HOME'] == str(home)
backup = home / 'backups/gateway-namespace-20260922'
backup.mkdir(parents=True, exist_ok=False)
shutil.copy2(path, backup / path.name)
shutil.copy2(home / '.env', backup / 'environment')
lock_dir = home / 'gateway-locks'
lock_dir.mkdir(mode=0o700, exist_ok=True)
data['EnvironmentVariables']['HERMES_GATEWAY_LOCK_DIR'] = str(lock_dir)
path.write_bytes(plistlib.dumps(data))
body = re.sub(r'^(?:export\s+)?HERMES_GATEWAY_LOCK_DIR=.*\n?', '', (home / '.env').read_text(), flags=re.MULTILINE)
(home / '.env').write_text(body.rstrip() + '\nHERMES_GATEWAY_LOCK_DIR=' + str(lock_dir) + '\n')
print('Quant gateway has its own official lock namespace; personal gateway remains in the default namespace.')
