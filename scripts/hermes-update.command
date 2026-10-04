#!/bin/bash
# User-facing release updater; no Python/source directory knowledge needed.
export PATH="/opt/homebrew/bin:/usr/local/bin:$HOME/.local/bin:$PATH"
python3 - "$@" <<'PY'
import json
from pathlib import Path
import subprocess
import sys

updater = Path.home() / '.hermes/scripts/hqa-hermes-update.sh'

def run(action):
    result = subprocess.run([str(updater), action], capture_output=True, text=True)
    try:
        report = json.loads(result.stdout)
    except ValueError:
        raise RuntimeError('无法读取更新结果。请查看 ~/.local/state/hermes-official 下的日志。')
    if result.returncode:
        raise RuntimeError(report.get('message', '更新检查失败，现有版本未标记为更新成功。'))
    return report

try:
    print('正在检查 Hermes 官方正式发行版……', flush=True)
    report = run('check')
    names = {'personal': '个人桌面运行版', 'project': '量化网页运行版'}
    for name, version in report.get('installed', {}).items():
        print(f'{names.get(name, name)}：{version}')
    if report.get('desktop_bundle_version'):
        print('桌面安装包版本：' + report['desktop_bundle_version'])
    print('官方最新发行标签：' + report.get('latest_release', {}).get('tag', '未知'))
    if report.get('migration_phase', 'complete') != 'complete':
        print('首次迁移验收尚未完成，暂不自动安装。')
    elif report['status'] == 'up_to_date':
        print('当前无需安装更新。桌面显示的“多少项更改”是开发分支提交数，不代表正式版安装失败。')
    elif report['status'] == 'update_available' and '--check-only' not in sys.argv:
        print('有新正式版。空闲时会备份、验证并安装；请不要关闭此窗口。', flush=True)
        report = run('apply')
        if report['status'] == 'applied':
            print('更新完成，可以正常打开 Hermes。')
        elif report['status'] == 'deferred':
            print('本次已延期，未强制中断工作。请正常退出 Hermes 桌面；空闲后的自动检查会继续处理。')
        else:
            print('当前状态：' + report['status'])
    elif report['status'] == 'update_available':
        print('有新正式版；本次仅检查，没有安装。')
    else:
        print('当前状态：' + report['status'])
except Exception as exc:
    print(str(exc), file=sys.stderr)
    sys.exit(1)
PY
hermes_update_exit=$?
if [[ -t 0 ]]; then
  read -r -p "按回车关闭这个窗口……"
fi
exit "$hermes_update_exit"
