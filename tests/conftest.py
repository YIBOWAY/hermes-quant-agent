"""Shared pytest hooks.

IntentPayloadStore refuses any world/group-writable ancestor on the authority
path chain. macOS default pytest basetemp under /tmp fails that check, so pin
basetemp inside the repo when the user did not override it.
"""

from __future__ import annotations

import os
import shutil
import stat
from pathlib import Path


def pytest_configure(config) -> None:  # type: ignore[no-untyped-def]
    if getattr(config.option, "basetemp", None):
        return
    root = Path(__file__).resolve().parent.parent / ".tmp-pytest"
    root.mkdir(mode=0o700, exist_ok=True)
    if not stat.S_ISDIR(root.lstat().st_mode):
        raise RuntimeError("pytest basetemp root must be a physical directory")
    root.chmod(0o700)
    managed = root / f"run-{os.getpid()}"
    config.option.basetemp = str(managed)
    config._hqa_managed_basetemp = str(managed)


def pytest_unconfigure(config) -> None:  # type: ignore[no-untyped-def]
    managed = getattr(config, "_hqa_managed_basetemp", None)
    if managed is None:
        return
    try:
        shutil.rmtree(managed)
    except FileNotFoundError:
        pass
