#!/usr/bin/env python3
"""Install the original pinned requirements into the ignored project venv."""
from pathlib import Path
import os
import subprocess
import sys
import venv

root = Path(__file__).resolve().parents[1]
if sys.version_info[:2] != (3, 10):
    raise SystemExit("Use Python 3.10 for this legacy compatibility environment; no dependency upgrades are performed.")
target = root / ".venv"
venv.EnvBuilder(with_pip=True).create(target)
python = target / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
subprocess.run([str(python), "-m", "pip", "install", "--disable-pip-version-check", "-r", str(root / "requirements.txt")], check=True, cwd=root)
print("Setup complete. Run the .venv Python with scripts/agent-check.py.")
