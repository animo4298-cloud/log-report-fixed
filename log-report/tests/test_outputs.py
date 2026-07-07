import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load_report():
    assert REPORT.exists(), "/app/report.json was not created"
    with REPORT.open() as f:
        return json.load(f)


def test_report_is_json_object_with_exact_keys():
    """Criterion 1: /app/report.json exists and is a single JSON object with
    exactly the keys total_requests, unique_ips, top_path."""
    report = _load_report()
    assert isinstance(report, dict), "report.json must contain a JSON object"
    assert set(report.keys()) == {"total_requests", "unique_ips", "top_path"}, (
        "report.json must contain exactly the keys "
        "total_requests, unique_ips, top_path"
    )


def test_total_requests_value():
    """Criterion 2: total_requests is the number of non-empty lines in
    /app/access.log (an integer)."""
    report = _load_report()
    assert isinstance(report["total_requests"], int), "total_requests must be an integer"
    assert report["total_requests"] == 6, (
        f"total_requests should be 6, got {report['total_requests']}"
    )


def test_unique_ips_value():
    """Criterion 3: unique_ips is the number of distinct client IP addresses
    (first whitespace-separated field of each line), as an integer."""
    report = _load_report()
    assert isinstance(report["unique_ips"], int), "unique_ips must be an integer"
    assert report["unique_ips"] == 3, (
        f"unique_ips should be 3, got {report['unique_ips']}"
    )


def test_top_path_value():
    """Criterion 4: top_path is the request path that appears most often in the
    log's request lines, as a string."""
    report = _load_report()
    assert isinstance(report["top_path"], str), "top_path must be a string"
    assert report["top_path"] == "/index.html", (
        f"top_path should be /index.html, got {report['top_path']!r}"
    )
