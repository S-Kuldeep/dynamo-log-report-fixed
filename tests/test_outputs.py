import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")


def _expected_stats():
    """Recompute the ground-truth stats directly from the source log."""
    paths, ips, total = Counter(), set(), 0
    with open(LOG_PATH) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    top_count = max(paths.values())
    top_paths = {p for p, c in paths.items() if c == top_count}
    return total, len(ips), top_paths


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    with open(REPORT_PATH) as f:
        return json.load(f)


def test_report_exists_and_is_valid_json():
    """Success criterion 1: /app/report.json exists and contains valid JSON."""
    report = _load_report()
    assert isinstance(report, dict)


def test_report_has_required_keys_and_types():
    """Success criterion 2: report has total_requests, unique_ips, top_path with correct types."""
    report = _load_report()
    assert "total_requests" in report and isinstance(report["total_requests"], int)
    assert "unique_ips" in report and isinstance(report["unique_ips"], int)
    assert "top_path" in report and isinstance(report["top_path"], str)


def test_total_requests_matches_log():
    """Success criterion 3: total_requests matches the true number of requests in the log."""
    report = _load_report()
    expected_total, _, _ = _expected_stats()
    assert report["total_requests"] == expected_total


def test_unique_ips_matches_log():
    """Success criterion 4: unique_ips matches the true number of distinct client IPs."""
    report = _load_report()
    _, expected_unique_ips, _ = _expected_stats()
    assert report["unique_ips"] == expected_unique_ips


def test_top_path_matches_log():
    """Success criterion 5: top_path matches the most frequently requested path."""
    report = _load_report()
    _, _, expected_top_paths = _expected_stats()
    assert report["top_path"] in expected_top_paths
