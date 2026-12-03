"""Argument parser construction for the FxRates command line."""

from __future__ import annotations

import argparse


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="fxrates", description="ECB currency rates service")
    parser.add_argument("command", nargs="?", help="command to run")
    parser.add_argument("path", nargs="?")
    parser.add_argument("extra", nargs="?")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8000)
    return parser
