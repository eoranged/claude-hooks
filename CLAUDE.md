# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

`claude-hooks` is a Python CLI tool (installable via `uv tool install`) that provides hook commands for Claude Code. Hooks are shell commands Claude Code runs on events like PreToolUse, PostToolUse, Notification, and Stop. This tool provides the CLI commands that those hooks invoke.

## Build & Development Commands

```bash
# Install for development
uv sync

# Run CLI directly
uv run claude-hooks --help
uv run claude-hooks <hook-name>

# Install globally as a tool
uv tool install .

# Run tests
uv run pytest tests/ -v

# Run a single test
uv run pytest tests/test_cli.py::test_help_exits_cleanly -v

# Lint
uv run ruff check src/ tests/
uv run ruff format --check src/ tests/

# Auto-fix lint issues
uv run ruff check --fix src/ tests/
uv run ruff format src/ tests/
```

## Architecture

```
src/claude_hooks/
├── cli.py          # Entry point — parses subcommands, reads JSON from stdin, dispatches to hooks
├── __main__.py     # python -m support
└── hooks/
    ├── base.py     # Hook ABC — all hooks subclass Hook and implement run()
    ├── __init__.py # Hook registry — HOOKS dict maps subcommand names to Hook instances
    └── ...         # Individual hook modules (one Hook subclass per file)
```

**Adding a new hook:**
1. Create `src/claude_hooks/hooks/my_hook.py` with a class extending `Hook`
2. Implement `run(self, args, stdin_data) -> int` (return 0 to allow, 2 to block)
3. Optionally override `add_arguments(self, parser)` for CLI args
4. Register it in `src/claude_hooks/hooks/__init__.py` in the `HOOKS` dict

**Hook protocol:** Claude Code passes event context as JSON via stdin. The hook's exit code controls behavior: 0 = allow/continue, 2 = block the tool use (for PreToolUse hooks). Output to stderr for logging; stdout JSON with a `"reason"` key to send block messages back to Claude.

## Conventions

- Python 3.11+, type hints everywhere
- Ruff for linting and formatting (line-length=120)
- `src/` layout with hatchling build backend
- Tests in `tests/` using pytest
