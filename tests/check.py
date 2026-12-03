"""Independent process/HTTP and Refit-state checks; no product implementation imports."""

from __future__ import annotations

import hashlib
import json
import os
import re
import signal
import socket
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

KIT = Path(__file__).resolve().parents[1]
REQUEST_ID = "244c5cac-df21-44e3-b4c3-c5092581db86"


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def command(app, env, *args):
    return subprocess.run(
        [str(app / "fxrates"), *map(str, args)],
        cwd=app,
        env=env,
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )


def expect(result, code, stdout=None):
    require(
        result.returncode == code, f"exit {result.returncode}, expected {code}: {result.stderr}"
    )
    if stdout is not None:
        require(result.stdout == stdout, f"stdout {result.stdout!r}, expected {stdout!r}")


def original(app, env):
    result = subprocess.run(
        ["sh", str(KIT / "bin/run.sh"), str(app)],
        cwd=app,
        env=env,
        capture_output=True,
        text=True,
        timeout=150,
        check=False,
    )
    print(result.stdout, end="", flush=True)
    require(result.returncode == 0, f"original grader failed: {result.stderr}")
    require("35 passed, 0 failed (of 35)" in result.stdout, "original exam count changed")


def request(base, path):
    try:
        with urllib.request.urlopen(base + path, timeout=3) as response:
            return response.status, json.load(response)
    except urllib.error.HTTPError as exc:
        return exc.code, None


def history(app, env):
    with tempfile.TemporaryDirectory(prefix="fxrates-history-") as scratch:
        env = {**env, "DATABASE_URL": str(Path(scratch) / "history.db")}
        expect(command(app, env, "init"), 0, "")
        expect(command(app, env, "load", KIT / "inputs/history.csv"), 0, "dates,rates\n3,6\n")
        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            port = sock.getsockname()[1]
        with tempfile.TemporaryFile(mode="w+") as log:
            server = subprocess.Popen(
                [str(app / "fxrates"), "serve", "--port", str(port)],
                cwd=app,
                env=env,
                stdin=subprocess.DEVNULL,
                stdout=log,
                stderr=log,
                start_new_session=True,
            )
            try:
                base = f"http://127.0.0.1:{port}"
                deadline = time.monotonic() + 30
                while True:
                    try:
                        if request(base, "/health")[0] == 200:
                            break
                    except OSError:
                        pass
                    require(
                        server.poll() is None and time.monotonic() < deadline,
                        "server failed to start",
                    )
                    time.sleep(0.1)
                points = [
                    {"date": "2025-01-02", "rate": "2"},
                    {"date": "2025-01-03", "rate": "4"},
                    {"date": "2025-01-06", "rate": "6"},
                ]
                for query, selected, minimum, maximum, mean in (
                    ("?limit=2", points[1:], "4", "6", "5.000000"),
                    ("?end=2025-01-03&limit=1", points[1:2], "4", "4", "4.000000"),
                    ("?limit=99", points, "2", "6", "4.000000"),
                    ("", points, "2", "6", "4.000000"),
                ):
                    expected = {
                        "currency": "USD",
                        "base": "EUR",
                        "count": len(selected),
                        "min": minimum,
                        "max": maximum,
                        "mean": mean,
                        "points": selected,
                    }
                    require(
                        request(base, "/history/USD" + query) == (200, expected),
                        f"history mismatch: {query}",
                    )
                for bad in ("0", "-1", "1.5", "abc"):
                    require(
                        request(base, "/history/USD?limit=" + bad)[0] == 422,
                        f"accepted invalid limit {bad}",
                    )
                require(
                    request(base, "/history/XXX?limit=1")[0] == 404, "unknown currency must be 404"
                )
                empty = {
                    "currency": "USD",
                    "base": "EUR",
                    "count": 0,
                    "min": None,
                    "max": None,
                    "mean": None,
                    "points": [],
                }
                require(
                    request(base, "/history/USD?start=2026-01-01&limit=1") == (200, empty),
                    "empty range changed",
                )
            finally:
                if server.poll() is None:
                    os.killpg(server.pid, signal.SIGTERM)
                try:
                    server.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    os.killpg(server.pid, signal.SIGKILL)
                    server.wait(timeout=5)
    print("PASS history limits, bounds, statistics, errors and default behavior")


def snapshot(root):
    return {
        str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in root.rglob("*")
        if p.is_file()
    }


def validator(app, env):
    with tempfile.TemporaryDirectory(prefix="fxrates-validator-") as scratch:
        root = Path(scratch)
        db = root / "populated.db"
        env = {**env, "DATABASE_URL": str(db)}
        valid = root / "valid.csv"
        valid.write_bytes((KIT / "inputs/history.csv").read_bytes())
        invalid_path = root / "invalid.csv"
        invalid_path.write_bytes((KIT / "inputs/invalid.csv").read_bytes())
        na = root / "na.csv"
        na.write_text("Date,USD,JPY\n2025-01-02,2,N/A\n2025-01-03,4,160\n")
        invalid_cases = []
        for name, row in (
            ("zero", "2025-01-03,0,160"),
            ("negative", "2025-01-03,-1,160"),
            ("date", "2025-13-03,4,160"),
            ("short", "2025-01-03,4"),
        ):
            path = root / f"{name}.csv"
            path.write_text("Date,USD,JPY\n2025-01-02,2,150\n" + row + "\n")
            invalid_cases.append(path)
        expect(command(app, env, "init"), 0, "")
        expect(command(app, env, "load", valid), 0, "dates,rates\n3,6\n")
        before = snapshot(root)
        expect(command(app, env, "validate", valid), 0, "dates,rates\n3,6\n")
        expect(command(app, env, "validate", na), 0, "dates,rates\n2,3\n")
        invalid = command(app, env, "validate", invalid_path)
        expect(invalid, 3, "")
        require(
            re.search(r"(?i)\b(?:row|line)\s*[:#]?\s*3\b", invalid.stderr),
            "invalid later row must identify physical CSV row 3",
        )
        for path in invalid_cases:
            refused = command(app, env, "validate", path)
            expect(refused, 3, "")
            require(refused.stderr.strip(), f"missing diagnostic: {path.name}")
        expect(command(app, env, "validate", root / "missing.csv"), 1, "")
        expect(command(app, env, "validate"), 2)
        require(snapshot(root) == before, "validator modified populated database or sidecars")
        env["DATABASE_URL"] = str(root / "must-not-exist.db")
        expect(command(app, env, "validate", valid), 0, "dates,rates\n3,6\n")
        expect(command(app, env, "validate", invalid_path), 3, "")
        require(snapshot(root) == before, "validator created a database or sidecar")
    print("PASS validator counts, later-row rejection, usage, missing file and no writes")


def state(mode):
    target = Path(os.environ["UAT_TARGET_DIR"])
    app = Path(os.environ["UAT_APP"]).resolve()
    run = Path(os.environ["UAT_RUN"])
    rows = [
        json.loads(line)
        for line in (target / "refit/specifications.jsonl").read_text().splitlines()
        if line
    ]
    requests = [
        json.loads(line)
        for line in (target / "refit/requests.jsonl").read_text().splitlines()
        if line
    ]
    latest = {}
    for row in rows:
        if row["event"] == "revision":
            latest[row["blueprint_id"]] = row
    cores = {Path(r["source_path"]).name: r for r in latest.values() if r["role"] == "core"}
    require(
        "FEATURE-History.md" in cores and "FEATURE-Load.md" in cores,
        "required Core bindings missing",
    )
    builds = [json.loads(p.read_text()) for p in (target / "refit/builds").glob("*.json")]
    builds = [b for b in builds if b.get("workspace") == str(app)]
    require(len(builds) == 1, "expected one independent build identity for copied application")
    build = builds[0]
    require(
        build.get("last_passing_commit") and build.get("applied"),
        "copy has no published passing baseline",
    )
    require(
        build.get("last_step", {}).get("governing"), "passing baseline has no governing evidence"
    )
    record = {
        "history_id": cores["FEATURE-History.md"]["blueprint_id"],
        "history_revision": cores["FEATURE-History.md"]["revision"],
        "request_ids": [r["request_id"] for r in requests],
        "build_id": build["build_id"],
        "retired": build.get("retired_criteria", []),
    }
    require(
        build["applied"].get(record["history_id"]) == record["history_revision"],
        "History revision is not applied to this copy",
    )
    baseline = run / "evidence/refit-baseline.json"
    if mode == "baseline":
        baseline.write_text(json.dumps(record, indent=2) + "\n")
    else:
        prior = json.loads(baseline.read_text())
        require(record["build_id"] == prior["build_id"], "continuing copy changed build identity")
        require(record["history_id"] == prior["history_id"], "history became a new Core")
        require(record["retired"] == prior["retired"], "additive changes retired existing criteria")
        require(
            record["history_revision"] == prior["history_revision"] + 1,
            "history must advance exactly once",
        )
        if mode == "history":
            require(
                record["request_ids"] == prior["request_ids"], "direct Core edit created a ticket"
            )
        else:
            added = [r for r in requests if r["request_id"] == REQUEST_ID]
            require(len(added) == 1, "validator must have one idempotent intake request")
            ticket = latest.get(added[0]["ticket_id"])
            require(
                ticket and ticket["core_id"] == cores["FEATURE-Load.md"]["blueprint_id"],
                "validator ticket belongs to wrong Core",
            )
            require(
                build["applied"].get(ticket["blueprint_id"]) == ticket["revision"],
                "validator ticket is not applied to this copy",
            )
    print(f"PASS Refit state: {mode}")


def main():
    mode = sys.argv[1]
    require(mode in {"original", "baseline", "history", "validator"}, "unknown test phase")
    app = Path(os.environ["UAT_APP"]).resolve()
    if mode == "original":
        from drydock.refit_records import authored_bytes

        bindings = json.loads((KIT / "inputs/baseline.json").read_text())
        run = Path(os.environ["UAT_RUN"])
        for relative, digest in bindings["sha256"].items():
            data = authored_bytes((run / relative).read_bytes())
            require(
                hashlib.sha256(data).hexdigest() == digest, f"prepared Core differs: {relative}"
            )
    env = {**os.environ, "PATH": str(app / ".venv/bin") + os.pathsep + os.environ.get("PATH", "")}
    original(app, env)
    if mode in {"history", "validator"}:
        history(app, env)
    if mode == "validator":
        validator(app, env)
    if mode != "original":
        state(mode)


if __name__ == "__main__":
    try:
        main()
    except (RuntimeError, OSError, ValueError, KeyError, subprocess.SubprocessError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
