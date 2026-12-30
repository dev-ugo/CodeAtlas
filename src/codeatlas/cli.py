from collections.abc import Sequence
import argparse
import sys


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="codeatlas",
        description="Explore and understand Python repositories.",
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True,
    )

    index_parser = subparsers.add_parser(
        "index",
        help="Index a public GitHub repository.",
        description="Index a public GitHub repository.",
    )
    index_parser.add_argument(
        "repository_url",
        help="URL of the GitHub repository.",
    )

    ask_parser = subparsers.add_parser(
        "ask",
        help="Ask a question about the indexed code.",
        description="Ask a question about the indexed code.",
    )
    ask_parser.add_argument(
        "question",
        help="The question you want to ask about the code.",
    )

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    print(f"Command '{args.command}' is not implemented yet.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
