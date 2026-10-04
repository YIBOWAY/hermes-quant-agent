"""Read installation identity and take private, non-destructive migration backups."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess
from datetime import datetime, timezone


def _git(root: Path, *args: str) -> str:
    return subprocess.check_output(['git', '-C', str(root), *args], text=True).strip()


def backup(home: Path, destination: Path) -> dict:
    """Copy user state and online SQLite snapshots; never alter the source."""
    os.umask(0o077)
    destination.mkdir(parents=True, exist_ok=False, mode=0o700)
    records = []

    def copy(source: Path, target: Path) -> None:
        if source.is_symlink():
            raise ValueError(f'backup refuses ambiguous symlink: {source}')
        target.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        shutil.copy2(source, target)
        target.chmod(0o600)
        records.append({'path': str(target.relative_to(destination)),
                        'sha256': hashlib.sha256(target.read_bytes()).hexdigest()})

    for name in ('config.yaml', '.env', 'auth.json', 'SOUL.md', 'active_profile'):
        source = home / name
        if source.is_file():
            copy(source, destination / 'home' / name)
    for name in ('cron', 'memories', 'skills', 'user-overrides', 'plugins', 'hooks', 'sessions'):
        source = home / name
        if source.exists():
            for item in source.rglob('*'):
                if '__pycache__' not in item.parts and item.is_file():
                    copy(item, destination / 'home' / item.relative_to(home))
    databases = []
    for source in sorted(home.glob('*.db')):
        target = destination / 'home' / source.name
        target.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        with sqlite3.connect(source.as_uri() + '?mode=ro', uri=True) as origin:
            with sqlite3.connect(target) as snapshot:
                origin.backup(snapshot)
                result = snapshot.execute('PRAGMA integrity_check').fetchall()
                if result != [('ok',)]:
                    raise RuntimeError(f'invalid SQLite backup: {source.name}')
        target.chmod(0o600)
        databases.append(source.name)
        records.append({'path': str(target.relative_to(destination)),
                        'sha256': hashlib.sha256(target.read_bytes()).hexdigest()})
    checkouts = []
    for label, root in (
        ('desktop-source', home / 'hermes-agent'),
        ('project-runtime', home / 'hermes-agent/.claude/worktrees/v2-integration'),
    ):
        if not root.exists():
            continue
        patch = subprocess.check_output(['git', '-C', str(root), 'diff', 'HEAD', '--binary'])
        (destination / f'{label}.patch').write_bytes(patch)
        paths = subprocess.check_output(
            ['git', '-C', str(root), 'diff', 'HEAD', '--name-only', '-z']).decode().split('\0')
        for name in filter(None, paths):
            if (root / name).is_file():
                copy(root / name, destination / label / name)
        checkouts.append({'path': str(root), 'head': _git(root, 'rev-parse', 'HEAD'),
                          'patch_sha256': hashlib.sha256(patch).hexdigest()})
    receipt = {'schema': 1, 'created_at': datetime.now(timezone.utc).isoformat(),
               'source_home': str(home), 'checkouts': checkouts,
               'databases_integrity_ok': databases, 'files': records,
               'scope': 'default Hermes home; excludes caches, log files and system keychain'}
    (destination / 'manifest.json').write_text(json.dumps(receipt, indent=2) + '\n')
    return {'backup': str(destination), 'files': len(records), 'databases': databases,
            'checkouts': checkouts}


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--home', type=Path, default=Path.home() / '.hermes')
    p.add_argument('--destination', type=Path, required=True)
    args = p.parse_args()
    print(json.dumps(backup(args.home.resolve(), args.destination.resolve())))


if __name__ == '__main__':
    main()
