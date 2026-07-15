"""Verifier for dynamo/log-report.

Ground truth is recomputed here directly from /app/access.log using parsing
logic independent of solution/solve.py (never trust a value just because
solve.py also produces it) so a stub or wrong-valued report.json fails.
"""
import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")

REQUEST_RE = re.compile(r'"[A-Z]+\s+(\S+)\s+HTTP/\d\.\d"')


def _expected_report():
    total = 0
    ips = set()
    paths = Counter()
    for raw_line in LOG_PATH.read_text().splitlines():
        line = raw_line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split(" ", 1)[0])
        match = REQUEST_RE.search(line)
        if match:
            paths[match.group(1)] += 1
    top_path = paths.most_common(1)[0][0] if paths else None
    return {"total_requests": total, "unique_ips": len(ips), "top_path": top_path}


def _load_report():
    assert REPORT_PATH.exists(), f"no report found at {REPORT_PATH}"
    try:
        return json.loads(REPORT_PATH.read_text())
    except json.JSONDecodeError as exc:
        raise AssertionError(f"{REPORT_PATH} is not valid JSON: {exc}")


def test_report_is_valid_json():
    """Criterion 1: /app/report.json exists and is a valid JSON object."""
    report = _load_report()
    assert isinstance(report, dict), "report.json must contain a JSON object"


def test_total_requests_correct():
    """Criterion 2: total_requests equals the number of non-blank log lines."""
    report = _load_report()
    expected = _expected_report()
    assert "total_requests" in report, "report.json is missing 'total_requests'"
    assert report["total_requests"] == expected["total_requests"], (
        f"total_requests: expected {expected['total_requests']}, "
        f"got {report['total_requests']}"
    )


def test_unique_ips_correct():
    """Criterion 3: unique_ips equals the number of distinct client IPs."""
    report = _load_report()
    expected = _expected_report()
    assert "unique_ips" in report, "report.json is missing 'unique_ips'"
    assert report["unique_ips"] == expected["unique_ips"], (
        f"unique_ips: expected {expected['unique_ips']}, got {report['unique_ips']}"
    )


def test_top_path_correct():
    """Criterion 4: top_path is the most-requested path, ties broken by first appearance."""
    report = _load_report()
    expected = _expected_report()
    assert "top_path" in report, "report.json is missing 'top_path'"
    assert report["top_path"] == expected["top_path"], (
        f"top_path: expected {expected['top_path']!r}, got {report['top_path']!r}"
    )
