#!/usr/bin/env python3
"""Prepare a new project-owned Hermes home from a checked migration snapshot."""
import argparse
import json
import os
from pathlib import Path
import secrets
import shutil

import yaml


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--backup', type=Path, required=True)
    p.add_argument('--home', type=Path, required=True)
    p.add_argument('--project', type=Path, required=True)
    p.add_argument('--port', type=int, default=8652)
    args = p.parse_args()
    os.umask(0o077)
    source = args.backup / 'home'
    args.home.mkdir(mode=0o700, exist_ok=False, parents=True)
    for name in ('auth.json', 'SOUL.md', 'state.db'):
        if (source / name).is_file():
            shutil.copy2(source / name, args.home / name)
            (args.home / name).chmod(0o600)
    for name in ('skills', 'memories', 'sessions'):
        if (source / name).is_dir():
            shutil.copytree(source / name, args.home / name)
    config = yaml.safe_load((source / 'config.yaml').read_text())
    # A project runtime has its own listener and no messaging/calendar workers.
    config['platforms'] = {name: {'enabled': False} for name in (
        'discord', 'telegram', 'slack', 'feishu', 'whatsapp', 'signal', 'matrix',
        'weixin', 'wecom', 'dingtalk', 'email', 'sms', 'mattermost', 'relay')}
    token = secrets.token_urlsafe(36)
    config['gateway'] = {'api_server': {'enabled': True, 'host': '127.0.0.1',
                                        'port': args.port, 'key': token}}
    for key in ('API_SERVER_ENABLED', 'API_SERVER_DURABLE_RUNS', 'API_SERVER_KEY'):
        config.pop(key, None)
    config['terminal']['cwd'] = str(args.project.resolve())
    config['plugins'] = {'enabled': []}
    (args.home / 'config.yaml').write_text(yaml.safe_dump(config, allow_unicode=True, sort_keys=False))
    # Provider secrets only. Channel tokens and existing listener settings must
    # not activate a second message consumer in this independent home.
    prefixes = ('OPENAI_', 'ANTHROPIC_', 'OPENROUTER_', 'XAI_', 'GROK_', 'NOUS_',
                'HTTP_PROXY=', 'HTTPS_PROXY=', 'ALL_PROXY=', 'NO_PROXY=')
    env = []
    if (source / '.env').is_file():
        env = [line for line in (source / '.env').read_text().splitlines()
               if line.removeprefix('export ').startswith(prefixes)]
    env += ['API_SERVER_ENABLED=true', 'API_SERVER_HOST=127.0.0.1',
            'HERMES_GATEWAY_LOCK_DIR=' + str(args.home / 'gateway-locks'),
            f'API_SERVER_PORT={args.port}', f'API_SERVER_KEY={token}']
    (args.home / '.env').write_text('\n'.join(env) + '\n')
    (args.home / 'api.key').write_text(token + '\n')
    print(json.dumps({'home': str(args.home), 'port': args.port,
                      'credentials': 'preserved privately', 'scheduled_jobs_copied': 0}))


if __name__ == '__main__':
    main()
