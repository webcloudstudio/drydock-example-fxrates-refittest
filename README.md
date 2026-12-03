# FxRates Refit test

This kit tests the FxRates run supplied with `--original-run`. It copies that passing run, applies
every change at once, and runs one refit, one build and one test. Target: under 10 minutes.

```bash
drydock uat FxRates_RefitTest --uat-root "$PWD/uat" \
  --original-run "$PWD/uat/FxRates/runs/<run-id>"
```

| Step | Command | Check |
|---|---|---|
| 1. Copy | the runner copies the original run | exit code |
| 2. Change | `scenario.py change` writes every change | exit code |
| 3. Refit | `drydock refit FxRates` | exit code |
| 4. Build | `drydock build FxRates`, with repair | exit code |
| 5. Test | `scenario.py test` | 35-check suite plus one live check per change |
| 6. Integrate | `scenario.py integrate`, `drydock refit FxRates`, `scenario.py nothing-owed` | exit codes, nothing to build |
| 7. Score | the runner's final scoring | verdict |

The changes, each on a different Blueprint:

| Change | Input | Live check |
|---|---|---|
| Blueprint edit | Direct edit of the History Blueprint: default limit 100 | `GET /history/USD` returns the newest 100 points |
| Ticket | `refit add` on the Load Blueprint: read-only `validate` command, four criteria | `fxrates validate` counts, rejections, usage, no writes |
| Plain text | Request in the change inbox: `GET /currencies?prefix=` filter. Names no Blueprint | prefix filters the list; no prefix is unchanged |
| Database | `DATABASE.md` storage-only edit: one index | covered by the 35-check suite |

The kit trusts exit codes. Refit, build and integrate fail on their own errors. The plain-text
request contains the route and no Blueprint name. If Refit cannot find its owner, step 3 fails.
The source run must contain exactly one Manifest story providing `GET /history/{code}` and one
providing `fxrates load`.
