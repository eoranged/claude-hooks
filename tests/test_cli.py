"""Tests for CLI entry point."""

import subprocess
import sys


def test_help_exits_cleanly():
    result = subprocess.run([sys.executable, "-m", "claude_hooks", "--help"], capture_output=True, text=True)
    assert result.returncode == 0
    assert "hook" in result.stdout.lower()


def test_no_args_exits_with_error():
    result = subprocess.run([sys.executable, "-m", "claude_hooks"], capture_output=True, text=True)
    assert result.returncode == 1
