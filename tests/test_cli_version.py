"""Version CLI tests for nexu."""

import os
import subprocess
import sys
from pathlib import Path

from typer.testing import CliRunner

from nexu import __version__
from nexu.cli import app


def test_cli_version_flags() -> None:
    runner = CliRunner()
    expected = f"nexu {__version__}\n"
    for flag in ("--version", "-V"):
        result = runner.invoke(app, [flag])
        assert result.exit_code == 0
        assert result.stdout == expected


def test_cli_version_subprocess() -> None:
    repo_root = Path(__file__).resolve().parents[1]
    env = dict(os.environ)
    src_path = str(repo_root / "src")
    existing_pythonpath = env.get("PYTHONPATH")
    env["PYTHONPATH"] = f"{src_path}{os.pathsep}{existing_pythonpath}" if existing_pythonpath else src_path
    result = subprocess.run(
        [sys.executable, "-B", "-c", "import sys; from nexu.cli import app; sys.argv = ['nexu', '--version']; app()"],
        cwd=repo_root,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip() == f"nexu {__version__}"
