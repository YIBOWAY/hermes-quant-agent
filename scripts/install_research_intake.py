#!/usr/bin/env python3
"""Install the narrow intake wrapper/skill and optional persistent research worker."""
from __future__ import annotations

import argparse
import datetime as dt
import os
from pathlib import Path
import plistlib
import re
import shutil
import subprocess
import tempfile


def check_directory(path: Path) -> None:
    for ancestor in (path, *path.parents):
        if ancestor.is_symlink() or (ancestor.exists() and not ancestor.is_dir()):
            raise ValueError(f"unsafe install directory: {ancestor}")
    if path.exists() and path.stat().st_uid != os.getuid():
        raise ValueError(f"unsafe install directory: {path}")


def owned_directory(path: Path) -> None:
    check_directory(path)
    path.mkdir(parents=True, exist_ok=True)


def check_target(path: Path) -> None:
    check_directory(path.parent)
    if path.is_symlink() or (path.exists() and (not path.is_file() or path.stat().st_uid != os.getuid())):
        raise ValueError(f"unsafe install target: {path}")


def publish(path: Path, data: bytes, mode: int) -> None:
    check_target(path)
    owned_directory(path.parent)
    if path.exists() and path.read_bytes() == data:
        os.chmod(path, mode)
        print(f"unchanged: {path}")
        return
    if path.exists():
        stamp = dt.datetime.now(dt.UTC).strftime("%Y%m%dT%H%M%SZ")
        shutil.copy2(path, path.with_name(path.name + f".bak.{stamp}.{os.getpid()}"))
    fd, tmp = tempfile.mkstemp(prefix=path.name + ".install.", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.chmod(tmp, mode)
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)
    print(f"installed: {path}")


def main() -> None:
    repo = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--platform", type=Path, default=repo / "data/_runtime/agent-v02-work/ai-quant-platform")
    parser.add_argument("--hermes-home", type=Path, default=Path.home() / ".hermes")
    parser.add_argument("--install-worker", action="store_true")
    args = parser.parse_args()
    platform = args.platform.resolve()
    hermes = args.hermes_home.absolute()
    if not (platform / "src/quant_system/research/external_intake_cli.py").is_file():
        parser.error("intake module must be present in the selected Platform checkout")
    for path in (platform, hermes):
        if not re.fullmatch(r"/[A-Za-z0-9._/@%+=:,-]+", str(path)):
            parser.error("unsupported install path")
    check_directory(hermes)
    replacements = {
        "__HQA_PLATFORM_DIR__": str(platform),
        "__HERMES_SCRIPTS_DIR__": str(hermes / "scripts"),
    }
    targets = [
        (repo / "scripts/hqa-research-intake.sh", hermes / "scripts/hqa-research-intake.sh", 0o700),
        (repo / "skills/hermes/hqa-research-intake/SKILL.md", hermes / "skills/hqa-research-intake/SKILL.md", 0o600),
    ]
    prepared = []
    for source, target, mode in targets:
        check_target(target)
        text = source.read_text()
        for old, new in replacements.items():
            text = text.replace(old, new)
        prepared.append((target, text.encode(), mode))
    wrapper = hermes / "scripts/hqa-research-intake.sh"
    subprocess.run(["/bin/bash", "-n"], input=prepared[0][1], check=True)
    if not args.install_worker:
        for target, data, mode in prepared:
            publish(target, data, mode)
        return
    label = "com.aiquant.external-research-worker"
    logs = hermes / "logs/external-research"
    check_directory(logs)
    plist = Path.home() / "Library/LaunchAgents" / (label + ".plist")
    check_target(plist)
    spec = {
        "Label": label,
        "ProgramArguments": [str(wrapper), "run-once"],
        "StartInterval": 300,
        "RunAtLoad": False,
        "ProcessType": "Background",
        "WorkingDirectory": str(platform),
        "EnvironmentVariables": {"HOME": str(Path.home()), "USER": os.environ.get("USER", Path.home().name), "PATH": "/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"},
        "StandardOutPath": str(logs / "worker.log"),
        "StandardErrorPath": str(logs / "worker-error.log"),
        "ThrottleInterval": 60,
    }
    domain = f"gui/{os.getuid()}"
    probe = subprocess.run(["launchctl", "print", f"{domain}/{label}"], capture_output=True)
    unchanged_spec = False
    if probe.returncode == 0:
        unchanged_spec = plist.is_file() and plist.read_bytes() == plistlib.dumps(spec)
        if not unchanged_spec and re.search(
            rb"^\s*pid\s*=\s*[1-9][0-9]*\s*$", probe.stdout, re.MULTILINE,
        ):
            raise RuntimeError("research worker is active; unchanged running job preserved")
    # All targets, shell syntax and loaded-worker decisions pass before any write.
    for target, data, mode in prepared:
        publish(target, data, mode)
    owned_directory(logs)
    if unchanged_spec:
        print(f"already loaded: {label}; existing worker preserved")
        return
    publish(plist, plistlib.dumps(spec), 0o600)
    if probe.returncode == 0:
        subprocess.run(["launchctl", "bootout", f"{domain}/{label}"], check=True)
    subprocess.run(["launchctl", "bootstrap", domain, str(plist)], check=True)
    print(f"loaded: {label}; interval=300s; no paper-cycle invocation")


if __name__ == "__main__":
    main()
