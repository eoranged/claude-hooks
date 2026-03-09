"""Base hook interface."""

import argparse
from abc import ABC, abstractmethod
from typing import Any


class Hook(ABC):
    """Base class for all Claude Code hooks."""

    description: str = ""

    def add_arguments(self, parser: argparse.ArgumentParser) -> None:
        """Add hook-specific CLI arguments."""

    @abstractmethod
    def run(self, args: argparse.Namespace, stdin_data: dict[str, Any] | None) -> int:
        """Execute the hook. Returns exit code (0=allow, 2=block with reason)."""
        ...
