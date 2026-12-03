"""Command dispatch for command implementations owned by later stories."""

from __future__ import annotations

import argparse
import sys


def dispatch(args: argparse.Namespace) -> int:
    try:
        if args.command == "init":
            import os
            from persistence import initialize_database
            dsn = os.environ.get("DATABASE_URL") or os.environ.get("DATABASE_PATH") or "data/app.db"
            db = initialize_database(dsn)
            db.close()
            return 0
        if args.command == "load":
            if not args.path or args.extra is not None:
                print("error: load requires a CSV path", file=sys.stderr)
                return 2
            from services.ecb_loader import load_ecb_file
            dates, rates = load_ecb_file(args.path)
            print("dates,rates")
            print(f"{dates},{rates}")
            return 0
        if args.command == "validate":
            if not args.path or args.extra is not None:
                print("error: validate requires a CSV path", file=sys.stderr)
                return 2
            from services.ecb_loader import validate_ecb_file
            dates, rates, _ = validate_ecb_file(args.path)
            print("dates,rates")
            print(f"{dates},{rates}")
            return 0
        if args.command == "fetch":
            if args.path is not None or args.extra is not None:
                print("error: fetch takes no arguments", file=sys.stderr)
                return 2
            from services.ecb_fetch import download_archive, load_ecb_archive
            dates, rates = load_ecb_archive(download_archive())
            print("dates,rates")
            print(f"{dates},{rates}")
            return 0
        if args.command == "serve":
            import uvicorn
            uvicorn.run("app_server.main:app", host=args.host, port=args.port)
            return 0
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 3
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if args.command is None:
        return 2
    print(f"error: command '{args.command}' is not available", file=sys.stderr)
    return 2
