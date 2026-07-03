"""Verifier for the log-report task.

Grades the real outcome: the agent's /app/report.json must be a JSON object
whose values match the known-correct summary of the access.log shipped in the
environment image. Merely creating an (empty or wrong) file must NOT pass.

There is exactly one test per numbered success criterion in instruction.md.
"""

import json
from pathlib import Path

REPORT = Path("/app/report.json")

# Known-correct answer for the access.log baked into the environment image.
#   192.168.0.1 -> /index.html (x2), 192.168.0.2 -> /about.html + /index.html,
#   10.0.0.5    -> /api/login + /about.html
# => 6 requests, 3 unique IPs, /index.html is the most-requested path (3 hits).
EXPECTED = {
    "total_requests": 6,
    "unique_ips": 3,
    "top_path": "/index.html",
}


def load_report():
    """Load /app/report.json as a JSON object, or fail with a clear message."""
    assert REPORT.exists(), "no /app/report.json found"
    assert REPORT.stat().st_size > 0, "/app/report.json is empty"
    with REPORT.open() as f:
        data = json.load(f)  # invalid JSON fails the test here
    assert isinstance(data, dict), "report.json must be a single JSON object"
    return data


def test_report_is_valid_json_object():
    """Success criterion 1: /app/report.json exists and is a single valid JSON object."""
    load_report()


def test_total_requests():
    """Success criterion 2: total_requests equals the number of non-empty request lines."""
    data = load_report()
    assert data.get("total_requests") == EXPECTED["total_requests"], (
        f"total_requests: expected {EXPECTED['total_requests']}, "
        f"got {data.get('total_requests')!r}"
    )


def test_unique_ips():
    """Success criterion 3: unique_ips equals the number of distinct client IPs."""
    data = load_report()
    assert data.get("unique_ips") == EXPECTED["unique_ips"], (
        f"unique_ips: expected {EXPECTED['unique_ips']}, "
        f"got {data.get('unique_ips')!r}"
    )


def test_top_path():
    """Success criterion 4: top_path equals the most frequently requested path."""
    data = load_report()
    assert data.get("top_path") == EXPECTED["top_path"], (
        f"top_path: expected {EXPECTED['top_path']!r}, "
        f"got {data.get('top_path')!r}"
    )
