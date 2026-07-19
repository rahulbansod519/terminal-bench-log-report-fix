import json
from pathlib import Path


def load_report():
    report_path = Path("/app/report.json")
    assert report_path.exists(), "report.json not found"

    with report_path.open() as f:
        return json.load(f)


def test_report_created():
    """Success criterion: Save the results as JSON to /app/report.json."""
    assert Path("/app/report.json").exists()


def test_total_requests():
    """Success criterion: Count the total number of requests."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Success criterion: Count the number of unique client IP addresses."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Success criterion: Determine the most frequently requested path."""
    report = load_report()
    assert report["top_path"] == "/index.html"