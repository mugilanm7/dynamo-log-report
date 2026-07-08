import json
from pathlib import Path

REPORT = Path("/app/report.json")


def load_report():
    # Helper (not a test): load and parse the agent's output once for reuse.
    assert REPORT.exists(), "no /app/report.json found"
    with REPORT.open() as f:
        return json.load(f)


def test_valid_json_object():
    """Criterion 1: /app/report.json exists and is a single valid JSON object."""
    assert isinstance(load_report(), dict), "report.json must be a single JSON object"


def test_total_requests():
    """Criterion 2: total_requests equals the number of requests in the log."""
    assert load_report()["total_requests"] == 6


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IPs in the log."""
    assert load_report()["unique_ips"] == 3


def test_top_path():
    """Criterion 4: top_path equals the most frequently requested path."""
    assert load_report()["top_path"] == "/index.html"
