"""Use the existing loopback model proxy without duplicating OAuth credentials."""
from pathlib import Path
import os
import shutil
import yaml

os.umask(0o077)
home = Path.home() / '.hermes-quant-native'
path = home / 'config.yaml'
backup = home / 'backups/config-before-model-proxy-20260922.yaml'
backup.parent.mkdir(parents=True, exist_ok=True)
if not backup.exists():
    shutil.copy2(path, backup)
config = yaml.safe_load(path.read_text())
config['model'].update(provider='custom', base_url='http://127.0.0.1:8645/v1',
                       api_key='local-d34-proxy', api_mode='chat_completions')
path.write_text(yaml.safe_dump(config, allow_unicode=True, sort_keys=False))
print('Project model route: grok-4.6 through existing loopback proxy; OAuth stays personal-owned.')
