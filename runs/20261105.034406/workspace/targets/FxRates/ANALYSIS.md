# Blueprint Analysis: FxRates

## Commander Expectations

- assert callers can load ECB euro reference rates and retrieve rates, conversions, and currency history through a JSON API

## Crew

| Crew | Charge |
|---|---|
| Commander | Defines intent and decides what done means. |
| Team Lead | Confirms epic completeness and stakeholder expectations. |
| Planning Crew | Authors atomic specifications and the ordered Manifest. |
| Shipyard Crew | Builds the tickets without synchronous Commander access. |

## Story List

### Feature: Database Initialization and Rate Loading

| ID | Story | High-level AC |
|---|---|---|
| DATA-001 | Initialize the configured rate database | `fxrates init` creates missing schema through the persistence initializer, succeeds repeatedly, and preserves existing rates. |
| DATA-002 | Load and validate ECB history files | Valid rows are stored as published text, existing date/currency rates are replaced, and rejected files store nothing. |
| DATA-003 | Fetch and load ECB history | `fxrates fetch` downloads and extracts the ECB history file, loads it using the file rules, and reports operational download failures with exit code 1. |

### Feature: Command-Line Operation

| ID | Story | High-level AC |
|---|---|---|
| CLI-001 | Report load results and command errors | Successful loads report date and rate counts; usage, rejected-file, and operational errors use their specified exit codes and write diagnostics only to stderr. |

### Feature: Rate Query API

| ID | Story | High-level AC |
|---|---|---|
| API-001 | Serve health and database statistics | `/health` reports `{"status":"ok"}`; `/stats` reports publication and rate counts and date bounds, using null bounds for an empty store. |
| API-002 | List available currencies | `/currencies` returns EUR as the base and every stored currency in ascending order. |
| API-003 | Query rates by effective date | Date and latest rate requests return stored text rates for the latest publication on or before the requested date; requests without an effective publication return 404. |
| API-004 | Convert amounts between currencies | `/convert` returns the effective date, echoed amount, six-place half-even rate, and two-place half-even result; malformed or missing inputs return 422 and unknown currencies return 404. |
| API-005 | Query currency history | `/history` returns ordered points and exact summary statistics within inclusive optional bounds; currencies with no stored history return 404. |

### Feature: Automated Verification

| ID | Story | High-level AC |
|---|---|---|
| TEST-001 | Provide an offline automated test suite | `bin/test.sh` runs the complete pytest suite, including isolated persistence and stubbed-fetch coverage, and succeeds only when every test passes. |
| VERIFY-001 | Pass the supplied FxRates grader | The unfiltered supplied grader completes successfully against a fresh initialized store. |

## Story Guidance

Named stories planning must produce. Authoritative record: `STORY_GUIDANCE.json`.

None.

## Surfaced Acceptance Criteria

None.

## Source Inventory

| Path | Content kind | Disposition | Reason |
|---|---|---|---|
| `sources/INSTRUCTIONS.md` | markdown | analyzed | readable UTF-8 |
| `sources/eurofxref-hist_2025-01.csv` | text | analyzed | readable UTF-8 |
| `sources/eurofxref-hist_2025-02-03_04.csv` | text | analyzed | readable UTF-8 |
| `sources/eurofxref-hist_bad.csv` | text | analyzed | readable UTF-8 |
| `sources/run.sh` | code | analyzed | readable UTF-8 |

## Relationship Model

| Source or group | Relationship type | Related source or group | Evidence | Delivery implication |
|---|---|---|---|---|
| `sources/INSTRUCTIONS.md` | instruction-to-test | `sources/run.sh` | The instructions identify the supplied script as the scoring entry point and specify its command and HTTP checks. | Implement command and endpoint behavior against the staged harness; the terminal verification story runs it unfiltered. |
| `sources/run.sh` | test-kit-to-implementation | CLI and API stories | The script invokes `init`, `load`, and `serve`, then checks HTTP responses against known answers. | CLI initialization and loading precede API verification; all implementation stories precede `VERIFY-001`. |
| ECB CSV files | dependency | `DATA-002`, `DATA-003` | Valid January and February files and an invalid file are supplied as loader inputs. | Stage all three CSV fixtures for load and fetch tests. |
| `sources/INSTRUCTIONS.md` | dependency | `DATA-001`, `API-001`–`API-005` | The instructions define the generated persistence interface, database configuration, and API contract. | Initialize through the persistence library; API reads use the same configured store and observe completed loads. |
| `sources/INSTRUCTIONS.md` | dependency | `TEST-001` | The instructions require isolated stores, initializer use, offline tests, and a stubbed fetch. | The suite must initialize owned test stores, avoid network access, and cover successful and failed stubbed downloads. |
| `sources/run.sh` | dependency | `VERIFY-001` | The harness invokes the application executable and reads the CSV fixtures from its source directory. | Stage the harness and every referenced CSV under `sources/` with the executable at the application root. |

## Source Roles

| Path | Role | Plan disposition | Build disposition |
|---|---|---|---|
| `sources/INSTRUCTIONS.md` | normative specification and conformance test suite | prompt-only | none |
| `sources/eurofxref-hist_2025-01.csv` | asset | context | stage |
| `sources/eurofxref-hist_2025-02-03_04.csv` | asset | context | stage |
| `sources/eurofxref-hist_bad.csv` | asset | context | stage |
| `sources/run.sh` | conformance harness | context | stage |

## Planning Instructions

### Delivery Shape

This is a local command-line loader and JSON HTTP API backed by a configured SQLite store. The flow is: initialize the selected store through the generated persistence initializer, load validated ECB files or fetch and load the ECB history, then serve requests that read the same store. The API provides health, statistics, currencies, effective-date rates, conversions, and bounded currency history.

### Story Realization Map

| Story ID | Durable Blueprint scope | Evidence | Related files | Delivery need |
|---|---|---|---|---|
| DATA-001 | Explicit initialization of the selected store | `sources/INSTRUCTIONS.md` database and command-line sections | Generated persistence package and `schema.sql` | Capability |
| DATA-002 | Validate, atomically load, and replace ECB rates | `sources/INSTRUCTIONS.md` ECB history file rules | Three staged CSV fixtures | Capability |
| DATA-003 | Download, extract, and load ECB history | `sources/INSTRUCTIONS.md` command-line section | Fetch stub in the authored test suite | Integration |
| CLI-001 | Load summaries and command exit/error behavior | `sources/INSTRUCTIONS.md` command-line section | `sources/run.sh` | Capability |
| API-001 | Health and statistics routes | `sources/INSTRUCTIONS.md` HTTP API | `sources/run.sh` | Capability |
| API-002 | Available currency route | `sources/INSTRUCTIONS.md` HTTP API | `sources/run.sh` | Capability |
| API-003 | Effective-date and latest-rate routes | `sources/INSTRUCTIONS.md` HTTP API | `sources/run.sh` | Capability |
| API-004 | Currency conversion route and exact rounding | `sources/INSTRUCTIONS.md` HTTP API | `sources/run.sh` | Capability |
| API-005 | Currency history route and statistics | `sources/INSTRUCTIONS.md` HTTP API | `sources/run.sh` | Capability |
| TEST-001 | Isolated, offline automated suite and runner | `sources/INSTRUCTIONS.md` tests section | `bin/test.sh`, authored pytest suite | Test harness |
| VERIFY-001 | Full supplied-grader verification | `sources/run.sh` | All implementation stories and staged fixtures | Acceptance contract |

### Test and Acceptance Strategy

Keep focused tests bounded to the story behavior: persistence initialization and atomic loading, command results and failures, and each API route's success and error cases. Run the authored suite offline with fetch replaced by a stub. `VERIFY-001` is the single terminal full-suite story; its assertion uses `Suite: full` and runs `sh sources/run.sh` after all implementation stories. Sea Trial `st-001` verifies the same supplied grader by its exit status.

### Sequencing and Dependencies

Initialize the configured store before any load or API access. Complete database initialization and loader behavior before fetch/load integration and API stories. Implement focused tests alongside their capabilities; the test runner and suite must be available before terminal verification. `VERIFY-001` depends on all implementation stories and staged harness fixtures. The generated persistence package owns relational access and schema initialization.

### Source Conflicts and Gaps

No unresolved source conflicts or blockers. FastAPI supplies an API reference entry point through its documented OpenAPI interface. The source defines the fetch failure exit code; tests use a stub and do not require network access.

## Analysis Notes
generated: 2026-11-04
blueprint: /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/workspace/targets/FxRates/blueprint

Quality: Ready
  blockers: 0
  questions: 0
  features: 5
  stories: 11
  stack: Python 3.11+, FastAPI, uvicorn, SQLite, pytest
  display_name: not proposed
  short_description: not proposed

None.
