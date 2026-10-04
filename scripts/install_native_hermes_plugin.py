#!/usr/bin/env python3
"""Install the external project plugin into the selected official Hermes home."""
import argparse
import os
from pathlib import Path
import shutil
import yaml

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--home', type=Path, required=True)
p.add_argument('--skills-from', type=Path, default=Path.home() / '.hermes/skills')
args = p.parse_args()
os.umask(0o077)
source = Path(__file__).resolve().parents[1] / 'plugins/hermes-quant'
destination = args.home / 'plugins/hermes-quant'
shutil.copytree(source, destination, dirs_exist_ok=True, ignore=shutil.ignore_patterns('__pycache__'))
config_path = args.home / 'config.yaml'
config = yaml.safe_load(config_path.read_text())
enabled = config.setdefault('plugins', {}).setdefault('enabled', [])
if 'hermes-quant' not in enabled:
    enabled.append('hermes-quant')
toolsets = config.setdefault('toolsets', [])
if 'hermes-quant' not in toolsets:
    toolsets.append('hermes-quant')
config_path.write_text(yaml.safe_dump(config, allow_unicode=True, sort_keys=False))
for source_skill in args.skills_from.glob('hqa-*'):
    if source_skill.is_dir() and (source_skill / 'SKILL.md').is_file():
        shutil.copytree(source_skill, args.home / 'skills' / source_skill.name, dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns('__pycache__'))
print('installed hermes-quant plugin:', destination)
