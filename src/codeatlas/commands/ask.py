from __future__ import annotations

import argparse
import sys

from codeatlas.commands.base import Subparsers


def register(subparsers: Subparsers) -> None:
    parser = subparsers.add_parser(
        "ask",
        help="Ask a question about the indexed code.",
        description="Ask a question about the indexed code.",
    )
    parser.add_argument(
        "question",
        help="The question you want to ask about the code.",
    )
    parser.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    print("Command 'ask' is not implemented yet.", file=sys.stderr)
    return 1
