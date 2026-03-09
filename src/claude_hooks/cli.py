"""CLI entry point for claude-hooks."""

import argparse
import json
import sys

from claude_hooks.hooks import HOOKS


def main() -> None:
    parser = argparse.ArgumentParser(description="Claude Code hooks for automating tasks")
    subparsers = parser.add_subparsers(dest="hook", help="Hook to run")

    for name, hook in HOOKS.items():
        sub = subparsers.add_parser(name, help=hook.description)
        hook.add_arguments(sub)

    args = parser.parse_args()

    if not args.hook:
        parser.print_help()
        sys.exit(1)

    # Claude hooks receive context via stdin as JSON
    stdin_data = None
    if not sys.stdin.isatty():
        raw = sys.stdin.read()
        if raw.strip():
            stdin_data = json.loads(raw)

    hook = HOOKS[args.hook]
    result = hook.run(args, stdin_data)
    sys.exit(result)
