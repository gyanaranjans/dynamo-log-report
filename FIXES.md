# log-report — defects found & fixes

Terminal-Bench 2 (Harbor) task repair. Six real defects were present; four of the
listed candidates were **not** real defects.

## Real defects fixed

1. **`task.toml` — `artifacts` is a string and points to the wrong file.**
   Was `artifacts = "/app/out.json"`. Fixed to a TB2 array pointing at the file
   the task actually produces: `artifacts = ["/app/report.json"]`.

2. **`environment/Dockerfile` — unpinned base image.** `FROM python:latest` is
   not reproducible. Pinned by digest:
   `FROM python:3.13-slim-bookworm@sha256:fcbd8dfc2605ba7c2eca646846c5e892b2931e41f6227985154a596f26ab8ed7`.

3. **Agent image leaks the reference solution.** The Dockerfile copied
   `solution_hint.py` (a full reference implementation) into `/app`. Removed the
   `COPY` line and deleted `environment/solution_hint.py`. The oracle now lives
   only under `solution/`, which is not part of the agent image.

4. **Verifier is gameable.** `tests/test_outputs.py` only checked that
   `report.json` existed and was non-empty — a no-op that `touch`es the file
   would pass. Rewrote it to load the JSON object and assert the real values
   (`total_requests=6`, `unique_ips=3`, `top_path=/index.html`) for the shipped
   log.

5. **`tests/test.sh` writes reward to the wrong path and omits `ctrf.json`.**
   Was writing `/app/reward.txt` with no CTRF report. Fixed to report under
   `/logs/verifier/`: `reward.txt` (1/0) and `ctrf.json` (via
   `pytest --ctrf /logs/verifier/ctrf.json`). Removed `set -e` so a failing
   verifier still records reward `0`.

6. **`instruction.md` is ambiguous and inconsistent with the verifier.** The
   original never named the output path, format, or fields. Rewrote it to
   specify `/app/report.json`, the exact JSON keys and their definitions, and
   numbered success criteria that match what the verifier checks.

## Candidates that were NOT real defects (left unchanged)

- **access.log is corrupted** — it is well-formed Apache combined-log lines.
- **task requires network at runtime** — it is fully offline log parsing.
  (Separately, `allow_internet` was tightened `true → false` for a hermetic,
  reproducible environment; the task never needed internet.)
- **oracle computes the wrong answer** — `solution/solve.py` produces the correct
  `{6, 3, /index.html}` report.
- **memory_mb too low** — 2048 MB is ample.

## Expected answer for the shipped log

```json
{"total_requests": 6, "unique_ips": 3, "top_path": "/index.html"}
```

## Verification performed

Docker daemon / the `tb`/`harbor` harness were not available in this environment,
so `harbor run` could not be executed end-to-end. The grading logic and CTRF
reporting were validated directly with `pytest==8.4.1` + `pytest-json-ctrf==0.3.5`
against a sandbox mirroring `/app`, `/tests`, `/logs/verifier`:

| Scenario                     | reward.txt | ctrf.json |
|------------------------------|:---------:|:---------:|
| oracle solution              |     1     |    yes    |
| no-op agent (no file)        |     0     |    yes    |
| gamed: empty file            |     0     |    yes    |
| gamed: wrong values          |     0     |    yes    |

This matches the required behaviour: `harbor run -p log-report -a oracle` → PASS
(reward 1), `harbor run -p log-report --agent nop` → FAIL (reward 0).
