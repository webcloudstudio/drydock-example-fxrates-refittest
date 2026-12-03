"""One-pass Refit test: write every change, refit once, build once, test once, integrate."""

from __future__ import annotations

import json
import os
import re
import signal
import socket
import subprocess
import sys
import tempfile
import time
from datetime import date, timedelta
from pathlib import Path

import check

OLD = "uat-history-default-100"
ROUTE = "GET /history/{code}"
LOAD_ROUTE = "fxrates load"
PREFIX = "uat-currencies-prefix"
VALIDATOR_REQUEST = "6f1d2c1e-3b0a-4c55-9a51-0c6f3d8e7a02"
VALIDATOR_ACS = (
    "validate-valid",
    "validate-later-row",
    "validate-missing",
    "validate-usage",
)


def require(value, message):
    if not value:
        raise RuntimeError(message)


def owner(manifest, route=ROUTE):
    # Only providers own the route; references in consumes are not ownership.
    blocks = re.split(r"(?m)^## story\b", manifest)
    owners = set()
    for block in blocks:
        provides = re.search(r"(?m)^provides:\s*(.+)$", block)
        implements = re.search(r"(?m)^implements:\s*(.+)$", block)
        if provides and implements and route in [v.strip() for v in provides[1].split(",")]:
            owners.update(v.strip() for v in implements[1].split(",") if v.strip())
    require(len(owners) == 1, f"expected one Manifest owner for {route}, found {sorted(owners)}")
    name = owners.pop()
    require(Path(name).name == name and name.endswith(".md"), "invalid owner path")
    return name


def criterion(name, limit):
    return f"""=== AC {name} ===
Intent: Unbounded currency history returns the newest {limit} points when more are available.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from datetime import date, timedelta
from app_server.testing import web_client
from persistence.testing import db_session

start = date(2098, 1, 1)
with db_session() as db:
    for n in range(201):
        db.rates.upsert(date=(start + timedelta(days=n)).isoformat(), currency="QZX", rate="2")
response = web_client().get("/history/QZX")
assert response.status_code == 200
body = response.json()
assert body["count"] == {limit}
assert len(body["points"]) == {limit}
assert body["points"][0]["date"] == (start + timedelta(days=201 - {limit})).isoformat()
assert body["points"][-1]["date"] == (start + timedelta(days=200)).isoformat()
=== END AC {name} ===
"""


def rows(path):
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def context():
    target = Path(os.environ["UAT_TARGET_DIR"])
    run = Path(os.environ["UAT_RUN"])
    return target, run, run / "evidence" / "refit-scenario.json"


def receipt_data():
    _, _, receipt = context()
    return json.loads(receipt.read_text()) if receipt.exists() else {}


def save(**values):
    _, _, receipt = context()
    data = receipt_data()
    data.update(values)
    receipt.write_text(json.dumps(data, indent=2) + "\n")
    return data


def drydock(*args, stdin=None):
    """Deterministic, model-free Refit verbs whose arguments are only known at run time."""
    result = subprocess.run(
        [sys.executable, "-m", "drydock", *map(str, args)],
        input=stdin,
        capture_output=True,
        text=True,
        timeout=600,
        check=False,
    )
    print(f"$ drydock {' '.join(map(str, args))} -> {result.returncode}")
    print(result.stdout, end="")
    print(result.stderr, end="", file=sys.stderr)
    return result


def registry():
    target, _, _ = context()
    records = rows(target / "refit/specifications.jsonl")
    latest, readiness, integrated = {}, {}, {}
    for r in records:
        if r.get("event") == "revision":
            latest[r["blueprint_id"]] = r
        elif r.get("event") == "readiness":
            readiness[r["blueprint_id"]] = r
        elif r.get("event") == "integrated":
            integrated[r["blueprint_id"]] = r
    return latest, readiness, integrated


def stories():
    """Manifest story blocks as {implements, state}; scheduler fields only."""
    target, _, _ = context()
    out = []
    for block in re.split(r"(?m)^## story\b", (target / "MANIFEST.md").read_text())[1:]:
        implements = re.search(r"(?m)^implements:\s*(.+)$", block)
        state = re.search(r"(?m)^state:\s*(.+)$", block)
        out.append({
            "implements": [v.strip() for v in implements[1].split(",")] if implements else [],
            "state": state[1].strip() if state else "",
        })
    return out


def pending():
    return [s for s in stories() if s["state"].startswith("pending")]


def ticket_for(local_id):
    """The one ticket revision carrying a criterion label; owners come from records only."""
    latest, readiness, integrated = registry()
    matches = [
        (r, c)
        for r in latest.values()
        if r.get("role") == "ticket"
        for c in r.get("criteria", [])
        if c.get("local_id") == local_id
    ]
    require(len(matches) == 1, f"expected one ticket carrying {local_id}, found {len(matches)}")
    row, crit = matches[0]
    return row, crit, readiness.get(row["blueprint_id"], {}), integrated.get(row["blueprint_id"])


def load_core():
    target, _, _ = context()
    return owner((target / "MANIFEST.md").read_text(), LOAD_ROUTE)


def database_core():
    target, _, _ = context()
    return target / "blueprint" / "DATABASE.md"


def ticket_text(title, body, *criteria):
    return f"# {title}\n\n{body}\n\n" + "\n".join(criteria)


def validator_criteria():
    rows_ok = "Date,USD,JPY\\n2025-01-02,2,150\\n2025-01-03,4,160\\n2025-01-06,6,180\\n"
    rows_bad = "Date,USD,JPY\\n2025-01-02,2,150\\n2025-01-03,0,160\\n"
    common = "import tempfile\nfrom pathlib import Path\nfrom cli.testing import cli_runner\n"
    return [
        f"""=== AC validate-valid ===
Intent: A valid ECB CSV validates with load's counts and exits 0.
Requires: python-package=pytest; scope=test

{common}
with tempfile.TemporaryDirectory() as d:
    path = Path(d) / "ok.csv"
    path.write_text("{rows_ok}")
    code, out, err = cli_runner("validate", str(path))
    assert code == 0
    assert out == "dates,rates\\n3,6\\n"
=== END AC validate-valid ===
""",
        f"""=== AC validate-later-row ===
Intent: An invalid later row exits 3 with empty stdout and a diagnostic naming physical row 3.
Requires: python-package=pytest; scope=test

{common}
with tempfile.TemporaryDirectory() as d:
    path = Path(d) / "bad.csv"
    path.write_text("{rows_bad}")
    code, out, err = cli_runner("validate", str(path))
    assert code == 3
    assert out == ""
    assert "3" in err
=== END AC validate-later-row ===
""",
        f"""=== AC validate-missing ===
Intent: A missing input file exits 1 with empty stdout.
Requires: python-package=pytest; scope=test

{common}
with tempfile.TemporaryDirectory() as d:
    code, out, err = cli_runner("validate", str(Path(d) / "missing.csv"))
    assert code == 1
    assert out == ""
=== END AC validate-missing ===
""",
        """=== AC validate-usage ===
Intent: validate without a file argument exits 2.
Requires: python-package=pytest; scope=test

from cli.testing import cli_runner

code, out, err = cli_runner("validate")
assert code == 2
=== END AC validate-usage ===
""",
    ]


VALIDATOR_PROSE = """Add `./fxrates validate <csv>` to the existing command line. It reuses the complete
ECB CSV validation rules of load without invoking the writing loader, checks every row before
reporting success, and never opens, initializes, creates or changes the configured database,
including on failure. Existing load/init/serve commands and HTTP endpoints keep their behavior.

Valid input exits 0 with exactly `dates,rates\\n<dates>,<rates>\\n`, counting dates with at least
one rate and non-N/A rates as load does. Invalid CSV exits 3 with empty stdout and a stderr
diagnostic naming the offending one-based physical CSV row. A missing file exits 1 with empty
stdout. A missing argument exits 2. Bad dates, zero/negative rates and short rows are invalid."""


PREFIX_PROSE = """Change GET /currencies: accept an optional `prefix` query parameter. When it is
supplied, return only the currencies whose code starts with that prefix, still ascending. Without
it the response is unchanged. `base` is always `EUR`."""


def prefix_criterion():
    return f"""=== AC {PREFIX} ===
Intent: The prefix query parameter filters the currency list; without it the list is unchanged.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from app_server.testing import web_client
from persistence.testing import db_session

with db_session() as db:
    for currency in ("QQA", "QQB", "QXA"):
        db.rates.upsert(date="2096-01-02", currency=currency, rate="2")
client = web_client()
body = client.get("/currencies?prefix=QQ").json()
assert body["base"] == "EUR"
assert body["currencies"] == ["QQA", "QQB"]
everything = client.get("/currencies").json()["currencies"]
assert {{"QQA", "QQB", "QXA"}} <= set(everything)
assert everything == sorted(everything)
=== END AC {PREFIX} ===
"""


# Step 2: every change, written before the one refit ------------------------------------------


def add_validator_ticket():
    """Ticket: a conformed ticket with acceptance criteria, filed against the Load Blueprint."""
    out = drydock(
        "refit",
        "add",
        os.environ["UAT_TARGET"],
        load_core(),
        "-",
        "--request-id",
        VALIDATOR_REQUEST,
        stdin=ticket_text("Read-only CSV validator", VALIDATOR_PROSE, *validator_criteria()),
    )
    require(out.returncode == 0, "refit add failed")


def prepare():
    target, _, receipt = context()
    path = target / "blueprint" / owner((target / "MANIFEST.md").read_text())
    text = path.read_text()
    require(OLD not in text, "scenario already applied; use a fresh source copy")
    revisions = rows(target / "refit/specifications.jsonl")
    matches = [
        r
        for r in revisions
        if r.get("event") == "revision"
        and r.get("role") == "core"
        and r.get("source_path") == f"blueprint/{path.name}"
    ]
    require(matches, "Manifest owner has no registered Core")
    core = matches[-1]
    receipt.write_text(
        json.dumps(
            {"path": path.name, "core_id": core["blueprint_id"], "revision": core["revision"]},
            indent=2,
        )
        + "\n"
    )
    path.write_text(
        text.rstrip()
        + "\n\n## Default history limit\n\nWhen no bounds are supplied, return at most the newest 100 points in ascending date order. Calculate count and statistics over the returned points. All other history behavior remains unchanged.\n\n"
        + criterion(OLD, 100)
    )
    print(f"Prepared direct edit of {path.name}")


def plain_text():
    """Plain text: a request dropped in the change inbox. Refit finds its owner."""
    target, _, _ = context()
    from drydock.ticket_paths import managed_ticket_directory

    directory = managed_ticket_directory(target)
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / "uat-currencies-prefix.md"
    require(not path.exists(), "plain-text request already exists")
    path.write_text(f"# Filter currencies by prefix\n\n{PREFIX_PROSE}\n\n" + prefix_criterion())
    print("Prepared plain-text change request")


def edit_database():
    """Database: a storage-only change (an index). No caller contract changes."""
    path = database_core()
    text = path.read_text()
    anchor = "- UNIQUE (date, currency)"
    require(anchor in text, "DATABASE rates constraint not found")
    path.write_text(text.replace(anchor, anchor + "\n- INDEX (currency, date)", 1))
    print("Prepared DATABASE storage edit")


def change():
    # refit add commits its ticket first; the file edits then wait for the one refit.
    add_validator_ticket()
    prepare()
    plain_text()
    edit_database()


# Step 5: one test of the built application --------------------------------------------------


def live(app=None):
    """Start the application once and check each change from outside."""
    app = Path(app or os.environ["UAT_APP"]).resolve()
    limit = 100
    with tempfile.TemporaryDirectory(prefix="fxrates-refit-live-") as scratch:
        root = Path(scratch)
        env = {
            **os.environ,
            "DATABASE_URL": str(root / "rates.db"),
            "PATH": str(app / ".venv/bin") + os.pathsep + os.environ.get("PATH", ""),
        }
        source = root / "history.csv"
        start = date(2020, 1, 1)
        source.write_text(
            "Date,USD,UAH\n" + "".join(f"{start + timedelta(days=n)},2,3\n" for n in range(201))
        )
        check.expect(check.command(app, env, "init"), 0, "")
        check.expect(check.command(app, env, "load", source), 0, "dates,rates\n201,402\n")
        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            port = sock.getsockname()[1]
        with tempfile.TemporaryFile(mode="w+") as log:
            server = subprocess.Popen(
                [str(app / "fxrates"), "serve", "--port", str(port)],
                cwd=app,
                env=env,
                stdout=log,
                stderr=log,
                start_new_session=True,
            )
            try:
                base = f"http://127.0.0.1:{port}"
                deadline = time.monotonic() + 30
                while True:
                    try:
                        if check.request(base, "/health")[0] == 200:
                            break
                    except OSError:
                        pass
                    require(
                        server.poll() is None and time.monotonic() < deadline,
                        "server failed to start",
                    )
                    time.sleep(0.1)
                status, body = check.request(base, "/history/USD")
                require(
                    status == 200 and body["count"] == limit and len(body["points"]) == limit,
                    "Blueprint edit: wrong default history limit",
                )
                require(
                    body["points"][0]["date"] == (start + timedelta(days=201 - limit)).isoformat()
                    and body["points"][-1]["date"] == (start + timedelta(days=200)).isoformat(),
                    "Blueprint edit: wrong history window",
                )
                print("PASS Blueprint edit: history default limit 100")
                status, body = check.request(base, "/currencies?prefix=US")
                require(
                    status == 200 and body == {"base": "EUR", "currencies": ["USD"]},
                    "plain text: prefix filter wrong",
                )
                status, body = check.request(base, "/currencies")
                require(
                    status == 200 and body == {"base": "EUR", "currencies": ["UAH", "USD"]},
                    "plain text: unfiltered list changed",
                )
                print("PASS plain text: currencies prefix filter")
            finally:
                if server.poll() is None:
                    os.killpg(server.pid, signal.SIGTERM)
                try:
                    server.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    os.killpg(server.pid, signal.SIGKILL)
                    server.wait(timeout=5)
    check.validator(app, env)
    print("PASS ticket: read-only CSV validator")


def test():
    app = Path(os.environ["UAT_APP"]).resolve()
    env = {**os.environ, "PATH": str(app / ".venv/bin") + os.pathsep + os.environ.get("PATH", "")}
    check.original(app, env)
    live(app)


# Step 6: integrate --------------------------------------------------------------------------


def integrate():
    """Fold the built validator ticket into the Load Blueprint."""
    row, _, _, _ = ticket_for(VALIDATOR_ACS[0])
    args = ["refit", "integrate", os.environ["UAT_TARGET"], load_core(), "--ticket"]
    require(drydock(*args, row["blueprint_id"]).returncode == 0, "refit integrate failed")


def nothing_owed():
    owed = sorted({name for s in pending() for name in s["implements"]})
    require(not owed, f"integration scheduled work: {owed}")
    print("PASS nothing to build after integration")


MODES = {
    "change": change,
    "test": test,
    "integrate": integrate,
    "nothing-owed": nothing_owed,
}


def main():
    MODES[sys.argv[1]]()


if __name__ == "__main__":
    try:
        main()
    except (RuntimeError, OSError, ValueError, KeyError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
