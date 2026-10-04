from __future__ import annotations

import importlib.util
import json
import os
import sys
import time
from pathlib import Path
from types import ModuleType

import pytest

REPO = Path(__file__).resolve().parent.parent
RUNTIME_SOURCE = REPO / "scripts/hermes/hqa-platform-runtime.py"
DATABASE_URL = "postgresql://runtime:secret@127.0.0.1:5432/quantplatform"


def _load_runtime() -> ModuleType:
    spec = importlib.util.spec_from_file_location(
        "hqa_platform_runtime_boundary_test",
        RUNTIME_SOURCE,
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _pid_exists(pid: int) -> bool:
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def _wait_for_pid_exit(pid: int, *, timeout: float = 3.0) -> bool:
    deadline = time.monotonic() + timeout
    while _pid_exists(pid) and time.monotonic() < deadline:
        time.sleep(0.02)
    return not _pid_exists(pid)


def test_chat_research_uses_fixed_python_and_replaces_python_injection(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    runtime = _load_runtime()
    data_root = tmp_path / "data"
    data_root.mkdir()
    observed: dict[str, object] = {}

    class Process:
        returncode = 0

        @staticmethod
        def communicate(*, input: bytes, timeout: float) -> None:
            observed["input"] = input
            observed["timeout"] = timeout

    def popen(argv, **kwargs):
        observed["argv"] = argv
        observed.update(kwargs)
        return Process()

    runtime_env = (
        "QS_DATABASE_ENABLED=true\n"
        f"QS_DATABASE_URL={DATABASE_URL}\n"
        "QS_DATABASE_AUTO_MIGRATE=false\n"
        f"QS_DATA_DIR={data_root}\n"
        f"QS_QUANT_BACKEND_PYTHON={Path(sys.executable).resolve()}\n"
    )
    monkeypatch.setattr(runtime, "_read_runtime_env", lambda: runtime_env)
    monkeypatch.setattr(runtime, "_HQA_DIR", REPO)
    checked_python = runtime._backend_python(runtime._runtime_values(runtime_env))
    assert checked_python == Path(sys.executable).resolve()
    monkeypatch.setattr(runtime, "_backend_python", lambda _values: checked_python)
    monkeypatch.setattr(runtime.subprocess, "Popen", popen)
    monkeypatch.setenv("PATH", str(tmp_path / "attacker-bin"))
    monkeypatch.setenv("PYTHONPATH", str(tmp_path / "attacker-pythonpath"))
    monkeypatch.setenv("PYTHONHOME", str(tmp_path / "attacker-pythonhome"))
    monkeypatch.setenv("PYTHONSTARTUP", str(tmp_path / "attacker-startup"))
    monkeypatch.setenv("PYTHONINSPECT", "1")
    monkeypatch.setenv("PYTHONUSERBASE", str(tmp_path / "attacker-userbase"))

    result = runtime._run_chat_research(b"{}\n")

    assert result == 0
    assert observed["argv"] == [
        str(Path(sys.executable).resolve()),
        "-B",
        "-s",
        "-m",
        "hqa.chat_research_cli",
    ]
    child_env = observed["env"]
    assert isinstance(child_env, dict)
    assert child_env["PYTHONPATH"] == str(REPO)
    for name in (
        "PYTHONHOME",
        "PYTHONSTARTUP",
        "PYTHONINSPECT",
        "PYTHONUSERBASE",
    ):
        assert name not in child_env
    assert child_env["QS_LIVE_TRADING_ENABLED"] == "false"
    assert observed["start_new_session"] is True


def test_chat_research_timeout_reaps_the_entire_process_group(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    runtime = _load_runtime()
    data_root = tmp_path / "data"
    data_root.mkdir()
    hqa_root = tmp_path / "hqa-root"
    package = hqa_root / "hqa"
    package.mkdir(parents=True)
    (package / "__init__.py").write_text("", encoding="utf-8")
    pids_path = tmp_path / "spawned-pids.json"
    child_code = (
        "import signal,time\n"
        "signal.signal(signal.SIGTERM, signal.SIG_IGN)\n"
        "while True: time.sleep(1)\n"
    )
    (package / "chat_research_cli.py").write_text(
        "import json,os,signal,subprocess,sys,time\n"
        f"child_code={child_code!r}\n"
        "child=subprocess.Popen([sys.executable,'-c',child_code])\n"
        f"open({str(pids_path)!r},'w',encoding='utf-8').write("
        "json.dumps({'parent':os.getpid(),'child':child.pid}))\n"
        "signal.signal(signal.SIGTERM, signal.SIG_IGN)\n"
        "while True: time.sleep(1)\n",
        encoding="utf-8",
    )
    runtime_env = (
        "QS_DATABASE_ENABLED=true\n"
        f"QS_DATABASE_URL={DATABASE_URL}\n"
        "QS_DATABASE_AUTO_MIGRATE=false\n"
        f"QS_DATA_DIR={data_root}\n"
        f"QS_QUANT_BACKEND_PYTHON={Path(sys.executable).resolve()}\n"
    )
    monkeypatch.setattr(runtime, "_read_runtime_env", lambda: runtime_env)
    monkeypatch.setattr(runtime, "_HQA_DIR", hqa_root)
    monkeypatch.setattr(runtime, "_CHAT_RESEARCH_TIMEOUT_SECONDS", 0.2)
    monkeypatch.setattr(runtime, "_PROCESS_TERMINATE_GRACE_SECONDS", 0.1)
    monkeypatch.setattr(runtime, "_PROCESS_GROUP_REAP_SECONDS", 1.0)
    monkeypatch.setattr(runtime, "_PROCESS_GROUP_POLL_SECONDS", 0.01)

    result = runtime._run_chat_research(b"{}\n")

    assert result == 78
    assert "platform_runtime_error=chat_research_timeout" in capsys.readouterr().err
    assert pids_path.is_file()
    pids = json.loads(pids_path.read_text(encoding="utf-8"))
    assert _wait_for_pid_exit(pids["parent"])
    assert _wait_for_pid_exit(pids["child"])
