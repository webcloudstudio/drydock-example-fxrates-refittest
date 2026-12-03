"""In-process command line entry point for FxRates."""

from __future__ import annotations

from cli.commands import dispatch
from cli.parser import build_parser


def main(argv: list[str] | None = None) -> int:
    """Dispatch a CLI invocation and return its status without exiting the process."""
    parser = build_parser()
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        # argparse uses SystemExit for help and usage errors; preserve its code for callers.
        return int(exc.code or 0)
    if args.command is None:
        return 2
    return dispatch(args)
