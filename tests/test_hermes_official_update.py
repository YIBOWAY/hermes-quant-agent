import pytest
import plistlib

from hqa import hermes_official_update as updater


def test_old_release_never_downgrades_newer_verified_snapshot():
    manifest = {'units': {'project': {'installed_commit_time': 200, 'release': None}}}
    assert updater.available(manifest, {'tag': 'v1', 'published_at': '1970-01-01T00:01:40Z'}) == []
    assert updater.available(manifest, {'tag': 'v2', 'published_at': '1970-01-01T00:05:00Z'}) == ['project']


def test_install_link_will_not_overwrite_real_source_tree(tmp_path):
    root = tmp_path / 'root'
    root.mkdir()
    with pytest.raises(RuntimeError):
        updater.replace_link(root, tmp_path / 'new')
    assert root.is_dir() and not root.is_symlink()


def test_personal_failed_activation_restores_app_link_and_config(tmp_path, monkeypatch):
    old, new, home = (tmp_path / s for s in ('old', 'new', 'home'))
    for p in (old, new, home):
        p.mkdir()
    link = home / 'hermes-agent'
    link.symlink_to(old, target_is_directory=True)
    (home / 'config.yaml').write_text('old config')
    app = tmp_path / 'Hermes.app'
    app.mkdir()
    (app / 'identity').write_text('old desktop')
    new_app = new / 'apps/desktop/release/mac-arm64/Hermes.app'
    new_app.mkdir(parents=True)
    (new_app / 'identity').write_text('new desktop')
    monkeypatch.setattr(updater, 'APP', app)
    monkeypatch.setattr(updater, 'busy', lambda *args: False)
    monkeypatch.setattr(updater, 'launch', lambda *args: None)
    def fail(*args, **kwargs):
        (home / 'config.yaml').write_text('new incompatible config')
        raise RuntimeError('simulated startup failure')
    monkeypatch.setattr(updater, 'command', fail)
    with pytest.raises(RuntimeError):
        updater.install('personal', {'home': str(home), 'link': str(link), 'service': 'test'}, new, {'tag': 'v1'}, tmp_path / 'receipt')
    assert link.resolve() == old
    assert (app / 'identity').read_text() == 'old desktop'
    assert (home / 'config.yaml').read_text() == 'old config'
    assert (tmp_path / 'receipt/personal/failed-state/config.yaml').read_text() == 'new incompatible config'


def test_busy_unit_does_not_stop_or_mutate_anything(tmp_path, monkeypatch):
    monkeypatch.setattr(updater, 'busy', lambda *args: True)
    monkeypatch.setattr(updater, 'launch', lambda *args: pytest.fail('must not stop'))
    assert updater.install('project', {}, tmp_path, {}, tmp_path) == {'status': 'deferred', 'reason': 'in_use'}


def test_managed_alias_does_not_dirty_vendor_but_wrong_alias_is_not_hidden(tmp_path):
    updater.ensure_venv_alias(tmp_path)
    assert (tmp_path / 'venv').is_symlink()
    assert (tmp_path / '.git/info/exclude').read_text().splitlines().count('/venv') == 1
    updater.ensure_venv_alias(tmp_path)
    assert (tmp_path / '.git/info/exclude').read_text().splitlines().count('/venv') == 1
    (tmp_path / 'venv').unlink()
    (tmp_path / 'venv').symlink_to('somewhere-else')
    with pytest.raises(RuntimeError, match='unexpected_venv_alias'):
        updater.ensure_venv_alias(tmp_path)


def test_actual_installation_version_and_local_changes_override_cached_manifest(tmp_path, monkeypatch):
    app = tmp_path / 'Hermes.app'
    (app / 'Contents').mkdir(parents=True)
    (app / 'Contents/Info.plist').write_bytes(plistlib.dumps({'CFBundleShortVersionString': '0.17.6'}))
    monkeypatch.setattr(updater, 'APP', app)
    def command(argv, **kwargs):
        if argv[:2] == ['git', 'show']:
            return '2000'
        if argv[:2] == ['git', 'status']:
            return ' M local.py'
        return '0.21.4'
    monkeypatch.setattr(updater, 'command', command)
    manifest = {'units': {'personal': {'link': str(tmp_path), 'version': '0.20.5', 'installed_commit_time': 1}}}
    updater.observe_installation(manifest)
    assert manifest['units']['personal']['version'] == '0.21.4'
    assert manifest['units']['personal']['installed_commit_time'] == 2000
    assert manifest['desktop_bundle_version'] == '0.17.6'
    assert updater.busy(manifest['units']['personal'], 'personal') is True
