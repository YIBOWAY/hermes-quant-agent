from __future__ import annotations

import importlib.util
from pathlib import Path
import subprocess
import sys

import pytest


@pytest.fixture
def installer(tmp_path, monkeypatch):
    source = Path(__file__).resolve().parents[1]
    spec = importlib.util.spec_from_file_location(
        "research_intake_installer", source / "scripts/install_research_intake.py",
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    repo = tmp_path / "repo"
    for relative in (
        "scripts/hqa-research-intake.sh",
        "skills/hermes/hqa-research-intake/SKILL.md",
    ):
        target = repo / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes((source / relative).read_bytes())
    monkeypatch.setattr(module, "__file__", str(repo / "scripts/install_research_intake.py"))
    home = tmp_path / "home"
    home.mkdir()
    monkeypatch.setattr(module.Path, "home", classmethod(lambda cls: home))
    platform = tmp_path / "platform"
    entry = platform / "src/quant_system/research/external_intake_cli.py"
    entry.parent.mkdir(parents=True)
    entry.write_text("# sealed placeholder\n")
    env = platform / "data/_runtime/agent-v0.2-backend.env"
    env.parent.mkdir(parents=True)
    env.write_text("SENTINEL=unchanged\n")
    env.chmod(0o600)
    hermes = home / ".hermes"
    launch_calls = []
    state = {"loaded": False, "pid": None}
    actual_run = subprocess.run

    def run(command, **kwargs):
        if command[0] != "launchctl":
            assert command == ["/bin/bash", "-n"]
            return actual_run(command, **kwargs)
        launch_calls.append(command[1])
        if command[1] == "print":
            output = f"\tpid = {state['pid']}\n".encode() if state["pid"] else b""
            return subprocess.CompletedProcess(command, 0 if state["loaded"] else 1, output)
        assert command[1] in {"bootstrap", "bootout"}
        state["loaded"] = command[1] == "bootstrap"
        return subprocess.CompletedProcess(command, 0)

    monkeypatch.setattr(module.subprocess, "run", run)

    def install(*, worker=False, selected_platform=platform):
        arguments = ["installer", "--platform", str(selected_platform), "--hermes-home", str(hermes)]
        if worker:
            arguments.append("--install-worker")
        monkeypatch.setattr(sys, "argv", arguments)
        module.main()

    return module, install, hermes, platform, env, state, launch_calls


def snapshot(root):
    return {
        str(path.relative_to(root)): (
            "symlink", str(path.readlink())
        ) if path.is_symlink() else (
            path.stat().st_mode, path.read_bytes() if path.is_file() else None
        )
        for path in root.rglob("*")
    }


def test_no_worker_install_is_idempotent_and_preserves_environment(installer):
    _module, install, hermes, _platform, env, _state, calls = installer
    original = env.read_bytes()
    install()
    first = snapshot(hermes)
    install()
    assert snapshot(hermes) == first
    assert env.read_bytes() == original
    assert (hermes / "scripts/hqa-research-intake.sh").stat().st_mode & 0o777 == 0o700
    assert (hermes / "skills/hqa-research-intake/SKILL.md").stat().st_mode & 0o777 == 0o600
    assert not list(hermes.rglob("*.bak.*"))
    assert calls == []


@pytest.mark.parametrize("unsafe", ["skills_ancestor", "last_target"])
def test_all_targets_preflight_before_any_publication(installer, tmp_path, unsafe):
    _module, install, hermes, _platform, _env, _state, calls = installer
    hermes.mkdir()
    other = tmp_path / "other"
    other.mkdir()
    if unsafe == "skills_ancestor":
        (hermes / "skills").symlink_to(other, target_is_directory=True)
    else:
        parent = hermes / "skills/hqa-research-intake"
        parent.mkdir(parents=True)
        (parent / "SKILL.md").symlink_to(other / "untouched.md")
    before = snapshot(tmp_path)
    with pytest.raises(ValueError, match="unsafe install"):
        install()
    assert snapshot(tmp_path) == before
    assert calls == []


def test_active_changed_spec_preserves_every_file_and_loaded_worker(installer, tmp_path):
    _module, install, _hermes, platform, _env, state, calls = installer
    install(worker=True)
    state["pid"] = 12345
    alternate = tmp_path / "alternate-platform"
    entry = alternate / "src/quant_system/research/external_intake_cli.py"
    entry.parent.mkdir(parents=True)
    entry.write_bytes((platform / "src/quant_system/research/external_intake_cli.py").read_bytes())
    before = snapshot(tmp_path)
    calls.clear()
    with pytest.raises(RuntimeError, match="worker is active"):
        install(worker=True, selected_platform=alternate)
    assert snapshot(tmp_path) == before
    assert calls == ["print"]
    assert state["loaded"] is True


def test_active_same_spec_never_unloads_worker(installer, tmp_path):
    _module, install, _hermes, _platform, _env, state, calls = installer
    install(worker=True)
    state["pid"] = 12345
    before = snapshot(tmp_path)
    calls.clear()
    install(worker=True)
    assert snapshot(tmp_path) == before
    assert calls == ["print"]
    assert state["loaded"] is True


def test_invalid_shell_source_is_rejected_before_publication(installer, tmp_path):
    module, install, _hermes, _platform, _env, _state, calls = installer
    template = Path(module.__file__).parent / "hqa-research-intake.sh"
    template.write_text('echo "unterminated\n')
    before = snapshot(tmp_path)
    with pytest.raises(subprocess.CalledProcessError):
        install()
    assert snapshot(tmp_path) == before
    assert calls == []
