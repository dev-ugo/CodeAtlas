from __future__ import annotations

from codeatlas.commands import ask, index
from codeatlas.commands.base import CommandModule, Subparsers

COMMANDS: tuple[CommandModule, ...] = (
    index,
    ask,
)


def register_commands(subparsers: Subparsers) -> None:
    for command in COMMANDS:
        command.register(subparsers)
