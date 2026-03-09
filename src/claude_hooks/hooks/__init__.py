"""Hook registry."""

from claude_hooks.hooks.base import Hook
from claude_hooks.hooks.example import ExampleHook

HOOKS: dict[str, Hook] = {
    "example": ExampleHook(),
}
