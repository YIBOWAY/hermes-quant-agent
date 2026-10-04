from __future__ import annotations

import tomllib
from pathlib import Path
from types import SimpleNamespace

import pytest


ROOT = Path(__file__).resolve().parent.parent


def test_default_pytest_basetemp_is_process_local(monkeypatch) -> None:
    import conftest

    config = SimpleNamespace(option=SimpleNamespace(basetemp=None))
    monkeypatch.setattr(conftest.os, "getpid", lambda: 1234)

    conftest.pytest_configure(config)

    assert Path(config.option.basetemp).name == "run-1234"


def test_default_pytest_basetemp_refuses_a_symlinked_root(
    monkeypatch,
    tmp_path: Path,
) -> None:
    import conftest

    repo = tmp_path / "repo"
    (repo / "tests").mkdir(parents=True)
    victim = tmp_path / "victim"
    victim.mkdir(mode=0o755)
    (repo / ".tmp-pytest").symlink_to(victim, target_is_directory=True)
    config = SimpleNamespace(option=SimpleNamespace(basetemp=None))
    monkeypatch.setattr(conftest, "__file__", str(repo / "tests" / "conftest.py"))

    with pytest.raises(RuntimeError, match="physical directory"):
        conftest.pytest_configure(config)

    assert config.option.basetemp is None
    assert victim.stat().st_mode & 0o777 == 0o755


def test_default_pytest_basetemp_cleans_only_its_process_directory(
    monkeypatch,
    tmp_path: Path,
) -> None:
    import conftest

    repo = tmp_path / "repo"
    (repo / "tests").mkdir(parents=True)
    root = repo / ".tmp-pytest"
    root.mkdir(mode=0o700)
    sibling = root / "run-sibling"
    sibling.mkdir()
    config = SimpleNamespace(option=SimpleNamespace(basetemp=None))
    monkeypatch.setattr(conftest, "__file__", str(repo / "tests" / "conftest.py"))
    monkeypatch.setattr(conftest.os, "getpid", lambda: 1234)

    conftest.pytest_configure(config)
    managed = Path(config.option.basetemp)
    managed.mkdir()
    (managed / "artifact").write_text("test", encoding="utf-8")
    conftest.pytest_unconfigure(config)

    assert not managed.exists()
    assert sibling.is_dir()


def test_release_packaging_metadata_is_complete_and_locked() -> None:
    pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))

    assert pyproject["build-system"] == {
        "requires": ["setuptools>=68", "wheel"],
        "build-backend": "setuptools.build_meta",
    }

    project = pyproject["project"]
    assert project["name"] == "hermes-quant-agent"
    assert project["version"] == "0.2.2"
    assert project["readme"] == "README.md"
    assert project["requires-python"] == ">=3.11"
    assert project["dependencies"] == []
    assert project["optional-dependencies"] == {"dev": ["pytest==8.4.2"]}

    assert pyproject["tool"]["setuptools"]["packages"]["find"] == {
        "where": ["."],
        "include": ["hqa*"],
        "namespaces": False,
    }

    lock = tomllib.loads((ROOT / "uv.lock").read_text(encoding="utf-8"))
    assert lock["requires-python"] == ">=3.11"
    packages = {
        (package["name"], package.get("version")): package
        for package in lock["package"]
    }
    assert ("hermes-quant-agent", "0.2.2") in packages
    assert ("pytest", "8.4.2") in packages
