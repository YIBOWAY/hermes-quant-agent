from __future__ import annotations

import os
import plistlib
import subprocess
from pathlib import Path


REPO = Path(__file__).resolve().parents[1]
LABEL = "com.aiquant.options-collect"


def _install_fixture(tmp_path: Path, *, with_wrapper: bool = True):
    # The installer derives ROOT from its own path, so copy it and the
    # template into a scratch repo and point HOME at a scratch home.
    repo = tmp_path / "repo"
    (repo / "scripts" / "launchd").mkdir(parents=True)
    installer = repo / "scripts" / "install_options_collect_launchagent.sh"
    installer.write_text(
        (REPO / "scripts" / "install_options_collect_launchagent.sh").read_text(
            encoding="utf-8"
        ),
        encoding="utf-8",
    )
    (repo / "scripts" / "launchd" / f"{LABEL}.plist.template").write_text(
        (REPO / "scripts" / "launchd" / f"{LABEL}.plist.template").read_text(
            encoding="utf-8"
        ),
        encoding="utf-8",
    )

    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    launchctl_log = tmp_path / "launchctl.log"
    launchctl = bin_dir / "launchctl"
    launchctl.write_text(
        "#!/bin/sh\nprintf '%s\\n' \"$*\" >> \"" + str(launchctl_log) + "\"\nexit 0\n",
        encoding="utf-8",
    )
    launchctl.chmod(0o700)
    plutil = bin_dir / "plutil"
    plutil.write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
    plutil.chmod(0o700)

    home = tmp_path / "home"
    wrapper = home / ".hermes" / "scripts" / "hqa-options-collect.sh"
    if with_wrapper:
        wrapper.parent.mkdir(parents=True)
        wrapper.write_text("#!/bin/bash\n", encoding="utf-8")
        wrapper.chmod(0o700)

    env = {
        **os.environ,
        "HOME": str(home),
        "QS_LAUNCHCTL_BIN": str(launchctl),
        "QS_PLUTIL_BIN": str(plutil),
    }
    return repo, installer, home, launchctl_log, env


def test_options_collect_installer_renders_schedule_and_bootstraps(
    tmp_path: Path,
) -> None:
    repo, installer, home, launchctl_log, env = _install_fixture(tmp_path)

    completed = None
    for _round in range(2):  # idempotent: the second run must also succeed
        completed = subprocess.run(
            ["/bin/bash", str(installer)],
            env=env,
            text=True,
            capture_output=True,
            check=False,
            timeout=20,
        )
        assert completed.returncode == 0, completed.stderr
    assert completed is not None
    assert "installed=" in completed.stdout

    rendered = home / "Library" / "LaunchAgents" / f"{LABEL}.plist"
    document = plistlib.loads(rendered.read_bytes())
    assert document["Label"] == LABEL
    assert document["ProgramArguments"] == [
        "/bin/bash",
        str(home / ".hermes" / "scripts" / "hqa-options-collect.sh"),
    ]
    # Mirrors cron `0 22 * * 1-6`: 22:00 local, Monday through Saturday.
    slots = {
        (int(item["Weekday"]), int(item["Hour"]), int(item["Minute"]))
        for item in document["StartCalendarInterval"]
    }
    assert slots == {(weekday, 22, 0) for weekday in range(1, 7)}
    assert document.get("RunAtLoad") is not True
    assert document.get("KeepAlive") is not True

    log_dir = (
        repo
        / "data"
        / "_runtime"
        / "agent-v02-work"
        / "ai-quant-platform"
        / "data"
        / "_runtime"
        / "logs"
    )
    out_log = log_dir / "options-collect.launchd.out.log"
    err_log = log_dir / "options-collect.launchd.err.log"
    assert document["StandardOutPath"] == str(out_log)
    assert document["StandardErrorPath"] == str(err_log)
    for log in (out_log, err_log):
        assert log.exists()
        assert (log.stat().st_mode & 0o777) == 0o600

    calls = launchctl_log.read_text(encoding="utf-8").splitlines()
    domain = f"gui/{os.getuid()}"
    assert f"bootout {domain}/{LABEL}" in calls
    assert f"bootstrap {domain} {rendered}" in calls
    assert calls.index(f"bootstrap {domain} {rendered}") > calls.index(
        f"bootout {domain}/{LABEL}"
    )


def test_options_collect_installer_refuses_a_missing_wrapper(tmp_path: Path) -> None:
    _repo, installer, home, launchctl_log, env = _install_fixture(
        tmp_path, with_wrapper=False
    )

    completed = subprocess.run(
        ["/bin/bash", str(installer)],
        env=env,
        text=True,
        capture_output=True,
        check=False,
        timeout=20,
    )

    assert completed.returncode == 78
    assert "wrapper_missing" in completed.stderr
    assert not (home / "Library" / "LaunchAgents" / f"{LABEL}.plist").exists()
    if launchctl_log.exists():
        assert "bootstrap" not in launchctl_log.read_text(encoding="utf-8")
