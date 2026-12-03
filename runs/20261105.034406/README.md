# FXRATES

- Short description: Drydock uat - FxRates is the web-service kit and the first to exercise FastAPI. The source is an original brief for a currency rates service: a command line loads the European Central Bank euro reference rate history into SQLite, and a FastAPI JSON API serves rates by date (resolved to the latest publication on or before it), conversions between any two currencies with exact decimal rounding, and a currency's history. The supplied grader, sources/run.sh, loads real ECB files for January 2025 plus two February dates, starts the server on a free local port, and makes 35 checks of command output and HTTP status and JSON body. Run with drydock uat FxRates. Source Repo: none, the brief is original to this kit; data from the ECB euro foreign exchange reference rates.
- Status: PROJECT COMPLETE

4 of 4 receipt claims proven. Open `index.html` for the linked proof kit; verify it with `sha256sum -c SHA256SUMS`.

## Receipt

| Claim | Verdict | Recorded outcome | Proof |
|---|---|---|---|
| Lifecycle completed | PASS | 17 lifecycle commands executed; the run ended at 17-score-release. | [result.json](result.json) |
| External conformance suite passed | PASS | sh sources/run.sh exited 0. | [evidence/commands/14-test.stdout.log](evidence/commands/14-test.stdout.log) |
| Release score passed | PASS | drydock score release exited 0. | [evidence/commands/17-score-release.stdout.log](evidence/commands/17-score-release.stdout.log) |
| Integrity verification passed | PASS | 880 files digested; verify with sha256sum -c SHA256SUMS. | [SHA256SUMS](SHA256SUMS) |

## Run facts

- Drydock: `0.8.0` (commit `c47d403ec3f5633a1ca47b0cadbe20d94be412f4`)
- Provider and model: `codex` / `gpt-5.6-luna`
- Platform: `Linux-6.6.87.2-microsoft-standard-WSL2-x86_64-with-glibc2.35` on Python `3.12.13`
- Run: `20261105.034406`
- Elapsed: 314.8s
- LLM calls: 4
- Tokens: cached 836,864; uncached 106,977; output 12,152
- LLM elapsed: 271.5s
- Build passes: 1; repairs: 6 attempts allowed
- Conformance: passed
- Advisory scores: acceptance=exit 0, build-report=exit 0, release=exit 0

## RUN SUMMARY

- Input specification: [`sources/INSTRUCTIONS.md`](sources/INSTRUCTIONS.md)
- Delivered Code: [`build/FxRates/`](build/FxRates)
- Test Results: [`evidence/commands/14-test.stdout.log`](evidence/commands/14-test.stdout.log)

## Commands

| # | Command | Exit | Elapsed | Output |
|---|---|---|---|---|
| 01-refit-F01-1-oracle — Write every change: Blueprint edit, ticket, plain-text request, database edit | `python3 /home/barlo/projects/drydock/uat/FxRates_RefitTest/tests/scenario.py change` | 0 | 0.4s | [stdout](evidence/commands/01-refit-F01-1-oracle.stdout.log) · [stderr](evidence/commands/01-refit-F01-1-oracle.stderr.log) |
| 02-refit-F01-2-drydock — drydock refit: turn every change into Manifest work | `/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python -m drydock refit FxRates` | 0 | 26.2s | [stdout](evidence/commands/02-refit-F01-2-drydock.stdout.log) · [stderr](evidence/commands/02-refit-F01-2-drydock.stderr.log) · [llm](evidence/commands/02-refit-F01-2-drydock.llm.log) |
| 03-refit-F01-3-ready — Ask whether any story is ready to build (status --ready) | `/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python -m drydock status FxRates --ready` | 0 | 0.2s | [stdout](evidence/commands/03-refit-F01-3-ready.stdout.log) · [stderr](evidence/commands/03-refit-F01-3-ready.stderr.log) |
| 04-refit-F01-3-build-1 — Build every story that is ready, with repair calls on failed checks | `/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python -m drydock build FxRates --override --repair-attempts 6` | 0 | 171.0s | [stdout](evidence/commands/04-refit-F01-3-build-1.stdout.log) · [stderr](evidence/commands/04-refit-F01-3-build-1.stderr.log) · [llm](evidence/commands/04-refit-F01-3-build-1.llm.log) |
| 05-refit-F01-3-ready — Ask whether any story is ready to build (status --ready) | `/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python -m drydock status FxRates --ready` | 1 | 0.2s | [stdout](evidence/commands/05-refit-F01-3-ready.stdout.log) · [stderr](evidence/commands/05-refit-F01-3-ready.stderr.log) |
| 06-refit-F01-3-complete — Confirm every story is implemented (status --check) | `/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python -m drydock status FxRates --check` | 1 | 0.1s | [stdout](evidence/commands/06-refit-F01-3-complete.stdout.log) · [stderr](evidence/commands/06-refit-F01-3-complete.stderr.log) |
| 07-after-refit-F01-3-build-status — Status snapshot for the report | `/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python -m drydock build status FxRates` | 0 | 0.1s | [stdout](evidence/commands/07-after-refit-F01-3-build-status.stdout.log) · [stderr](evidence/commands/07-after-refit-F01-3-build-status.stderr.log) |
| 08-after-refit-F01-3-target-status — Status snapshot for the report | `/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python -m drydock status FxRates` | 0 | 0.2s | [stdout](evidence/commands/08-after-refit-F01-3-target-status.stdout.log) · [stderr](evidence/commands/08-after-refit-F01-3-target-status.stderr.log) |
| 09-after-refit-F01-3-workspace-status — Status snapshot for the report | `/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python -m drydock status` | 0 | 0.1s | [stdout](evidence/commands/09-after-refit-F01-3-workspace-status.stdout.log) · [stderr](evidence/commands/09-after-refit-F01-3-workspace-status.stderr.log) |
| 10-refit-F01-4-oracle — Test the built application: 35-check suite plus one live check per change | `python3 /home/barlo/projects/drydock/uat/FxRates_RefitTest/tests/scenario.py test` | 0 | 3.8s | [stdout](evidence/commands/10-refit-F01-4-oracle.stdout.log) · [stderr](evidence/commands/10-refit-F01-4-oracle.stderr.log) |
| 11-refit-F02-1-oracle — drydock refit integrate: fold the validator ticket into the Load Blueprint | `python3 /home/barlo/projects/drydock/uat/FxRates_RefitTest/tests/scenario.py integrate` | 0 | 0.3s | [stdout](evidence/commands/11-refit-F02-1-oracle.stdout.log) · [stderr](evidence/commands/11-refit-F02-1-oracle.stderr.log) |
| 12-refit-F02-2-drydock — drydock refit: integration must schedule nothing | `/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python -m drydock refit FxRates` | 0 | 0.3s | [stdout](evidence/commands/12-refit-F02-2-drydock.stdout.log) · [stderr](evidence/commands/12-refit-F02-2-drydock.stderr.log) |
| 13-refit-F02-3-oracle — Check there is nothing to build | `python3 /home/barlo/projects/drydock/uat/FxRates_RefitTest/tests/scenario.py nothing-owed` | 0 | 0.0s | [stdout](evidence/commands/13-refit-F02-3-oracle.stdout.log) · [stderr](evidence/commands/13-refit-F02-3-oracle.stderr.log) |
| 14-test | `sh sources/run.sh` | 0 | 3.7s | [stdout](evidence/commands/14-test.stdout.log) · [stderr](evidence/commands/14-test.stderr.log) |
| 15-score-acceptance | `/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python -m drydock score ac FxRates` | 0 | 8.7s | [stdout](evidence/commands/15-score-acceptance.stdout.log) · [stderr](evidence/commands/15-score-acceptance.stderr.log) |
| 16-score-build-report | `/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python -m drydock score build FxRates` | 0 | 0.1s | [stdout](evidence/commands/16-score-build-report.stdout.log) · [stderr](evidence/commands/16-score-build-report.stderr.log) |
| 17-score-release | `/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python -m drydock score release FxRates` | 0 | 99.4s | [stdout](evidence/commands/17-score-release.stdout.log) · [stderr](evidence/commands/17-score-release.stderr.log) · [llm](evidence/commands/17-score-release.llm.log) |

## Evidence

- [`evidence/commands/`](evidence/commands) — stdout and stderr of every command
- [`evidence/prompts/`](evidence/prompts) — the assembled prompt for every LLM call
- [`evidence/provider_raw/`](evidence/provider_raw) — unmodified provider transcripts
- [`evidence/llm_logs/`](evidence/llm_logs) — call banners and token accounting
- [`result.json`](result.json) — the machine-readable record of this run
