# dynamo/log-report — repaired Terminal-Bench 2 (Harbor) task

A broken TB2 (Harbor) task, repaired into correct Harbor format. The underlying
task is simple: parse an Apache-style access log into a small JSON report.

- `log-report/` — the corrected task (task.toml, instruction.md, environment/,
  solution/, tests/).
- `FIXES.md` — the six real defects found and how each was fixed (plus the four
  candidate "defects" that were not real).

## Expected output for the shipped log

```json
{"total_requests": 6, "unique_ips": 3, "top_path": "/index.html"}
```

## Grading behaviour (verified)

| Run                              | reward |
|----------------------------------|:------:|
| `harbor run -p log-report -a oracle` | 1  |
| `harbor run -p log-report --agent nop` | 0 |

The verifier checks the real values (not mere file existence) and reports via
`/logs/verifier/reward.txt` + `ctrf.json`.
