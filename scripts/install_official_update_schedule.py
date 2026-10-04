"""Enable lightweight hourly release checks after two-installation acceptance."""
import json
import os
from pathlib import Path
import plistlib
import subprocess

state = Path.home() / '.local/state/hermes-official'
manifest = json.loads((state / 'installation.json').read_text())
if manifest.get('phase') != 'complete' or set(manifest['units']) != {'personal', 'project'}:
    raise SystemExit('Migration acceptance is not complete; no automatic installer enabled.')
root = Path(__file__).resolve().parents[1]
label = 'com.aiquant.hermes-official-update'
destination = Path.home() / 'Library/LaunchAgents' / (label + '.plist')
if destination.exists():
    raise SystemExit('An update schedule already exists; inspect it instead of duplicating.')
spec = {'Label': label, 'ProgramArguments': [str(root / '.venv/bin/python'), '-m',
        'hqa.hermes_official_update', 'auto'], 'WorkingDirectory': str(root),
        'StartCalendarInterval': {'Minute': 5}, 'RunAtLoad': False,
        'EnvironmentVariables': {'PATH': '/opt/homebrew/bin:/Users/sunyibo/.local/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin'},
        'StandardOutPath': str(state / 'automatic-update.out.log'),
        'StandardErrorPath': str(state / 'automatic-update.err.log')}
destination.write_bytes(plistlib.dumps(spec))
subprocess.run(['launchctl', 'bootstrap', f'gui/{os.getuid()}', str(destination)], check=True)
print('Hourly :05 release checks enabled; busy units defer; no immediate run.')
