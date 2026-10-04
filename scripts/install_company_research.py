#!/usr/bin/env python3
"""Install only company evidence wrapper and Skill, preserving replaced files."""

import argparse
from pathlib import Path
import re
import runpy
import subprocess


def main():
    repo = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--platform", type=Path, required=True)
    parser.add_argument("--hermes-home", type=Path, default=Path.home() / ".hermes")
    args = parser.parse_args()
    platform, hermes = args.platform.resolve(), args.hermes_home.absolute()
    for path in (platform, hermes):
        if not re.fullmatch(r"/[A-Za-z0-9._/@%+=:,-]+", str(path)):
            parser.error("unsupported install path")
    if not (platform / "src/quant_system/research/company_research_cli.py").is_file():
        parser.error("company research module must exist in the selected Platform checkout")
    helpers = runpy.run_path(str(repo / "scripts/install_research_intake.py"))
    helpers["check_directory"](hermes)
    sources = (
        (repo / "scripts/hqa-company-research.sh", hermes / "scripts/hqa-company-research.sh", 0o700),
        (repo / "skills/hermes/hqa-company-research/SKILL.md", hermes / "skills/hqa-company-research/SKILL.md", 0o600),
    )
    prepared = []
    for source, target, mode in sources:
        helpers["check_target"](target)
        body = source.read_text().replace("__HQA_PLATFORM_DIR__", str(platform))
        body = body.replace("__HERMES_SCRIPTS_DIR__", str(hermes / "scripts"))
        if re.search(r"__(?:HQA|HERMES)_[A-Z_]+__", body):
            raise ValueError("unsubstituted company Skill placeholder")
        prepared.append((target, body.encode(), mode))
    subprocess.run(["/bin/bash", "-n"], input=prepared[0][1], check=True)
    for target, body, mode in prepared:
        helpers["publish"](target, body, mode)


if __name__ == "__main__":
    main()
