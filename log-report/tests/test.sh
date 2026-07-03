#!/bin/bash
# Harbor verifier entrypoint.
# pytest + pytest-json-ctrf are baked into the environment image
# (environment/Dockerfile). Results are reported under /logs/verifier/:
#   - reward.txt : 1 if all checks pass, 0 otherwise
#   - ctrf.json  : machine-readable CTRF test report
# Note: no `set -e` — a failing verifier must still record reward 0.
set -uo pipefail

mkdir -p /logs/verifier

pytest /tests/test_outputs.py -rA \
  --ctrf /logs/verifier/ctrf.json
status=$?

if [ "$status" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

# Always exit 0: the reward file, not this script's exit code, is the result.
exit 0
