"""Example hook implementation."""

import argparse
import json
import sys
from typing import Any

from claude_hooks.hooks.base import Hook


class ExampleHook(Hook):
    """Example hook that logs tool usage."""

    description = "Example hook that logs tool use events to stderr"

    def run(self, args: argparse.Namespace, stdin_data: dict[str, Any] | None) -> int:
        if stdin_data:
            print(json.dumps(stdin_data, indent=2), file=sys.stderr)
        return 0
