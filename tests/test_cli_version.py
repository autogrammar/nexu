"""Version CLI tests for nexu."""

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
    result = subprocess.run(
        [sys.executable, "-B", "-c", "import sys; from nexu.cli import app; sys.argv = ['nexu', '--version']; app()"],
        cwd=repo_root,
        env={"PATH": "", "PYTHONPATH": str(repo_root / "src")},
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0
    assert result.stdout.strip() == f"nexu {__version__}"
