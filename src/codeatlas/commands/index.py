from __future__ import annotations

import argparse
import sys

from codeatlas.commands.base import Subparsers


def register(subparsers: Subparsers) -> None:
    parser = subparsers.add_parser(
        "index",
        help="Index a public GitHub repository.",
        description="Index a public GitHub repository.",
    )
    parser.add_argument(
        "repository_url",
        help="URL of the GitHub repository.",
    )
    parser.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    print("Command 'index' is not implemented yet.", file=sys.stderr)
    return 1
