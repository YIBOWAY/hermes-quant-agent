"""Move the owner's customized bundled skills to official external_dirs.

The local shadows are retained in a private backup, not deleted. Optional
skills that were never installed remain in the already preserved catalog.
"""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

import yaml


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--home', type=Path, required=True)
    parser.add_argument('--source', type=Path, required=True)
    args = parser.parse_args()
    os.umask(0o077)
    external = args.home / 'user-overrides/active-skills'
    backup = args.home / 'backups/skills-before-external-20260922'
    if backup.exists() or external.exists():
        raise SystemExit('An override migration already exists; verify its receipt before retrying.')
    names = subprocess.check_output(['git', '-C', str(args.source), 'diff', 'HEAD', '--name-only'], text=True).splitlines()
    selected = set()
    for name in names:
        path = Path(name)
        if path.parts[0] != 'skills':
            continue
        directory = args.source / path
        while directory != args.source and not (directory / 'SKILL.md').is_file():
            directory = directory.parent
        if directory == args.source:
            raise RuntimeError('skill root not found')
        selected.add(directory.relative_to(args.source / 'skills'))
    config_path = args.home / 'config.yaml'
    config = yaml.safe_load(config_path.read_text())
    configured = config.setdefault('skills', {}).setdefault('external_dirs', [])
    if not isinstance(configured, list):
        raise RuntimeError('external_dirs is not a list')
    backup.mkdir(parents=True)
    shutil.copy2(config_path, backup / 'config.yaml')
    records = []
    for relative in sorted(selected):
        source = args.source / 'skills' / relative
        target = external / relative
        shutil.copytree(source, target, ignore=shutil.ignore_patterns('__pycache__', '.DS_Store'))
        local = args.home / 'skills' / relative
        if local.exists():
            saved = backup / 'local-skills' / relative
            saved.parent.mkdir(parents=True, exist_ok=True)
            local.rename(saved)
        records.append({'skill': str(relative), 'external': str(target)})
    configured.append(str(external))
    with tempfile.NamedTemporaryFile(mode='w', dir=args.home, prefix='.config-overrides-', delete=False) as output:
        output.write(yaml.safe_dump(config, allow_unicode=True, sort_keys=False))
        temporary = Path(output.name)
    temporary.replace(config_path)
    (backup / 'receipt.json').write_text(json.dumps({'external': str(external), 'skills': records}, indent=2))
    print(json.dumps({'home': str(args.home), 'external_skills': len(records), 'backup': str(backup)}))


if __name__ == '__main__':
    main()
