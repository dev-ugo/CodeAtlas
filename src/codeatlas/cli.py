from collections.abc import Sequence
import argparse

from codeatlas.commands import register_commands


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="codeatlas",
        description="Explore and understand Python repositories.",
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True,
    )
    register_commands(subparsers)

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.handler(args)


if __name__ == "__main__":
    raise SystemExit(main())
