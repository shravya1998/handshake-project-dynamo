import json
from pathlib import Path

REPORT = Path("/app/report.json")
EXPECTED = {
    "total_requests": 6,
    "unique_ips": 3,
    "top_path": "/index.html",
}


def test_report_is_valid_json():
    """Criterion: findings are saved in JSON format at /app/report.json."""
    assert REPORT.exists(), "report.json not found"
    try:
        json.loads(REPORT.read_text())
    except json.JSONDecodeError as e:
        raise AssertionError(f"report.json is not valid JSON: {e}")


def test_total_requests():
    """Criterion: report states the correct total number of requests (6)."""
    data = json.loads(REPORT.read_text())
    assert "total_requests" in data, "missing key: total_requests"
    assert data["total_requests"] == EXPECTED["total_requests"], (
        f"total_requests: expected {EXPECTED['total_requests']}, got {data['total_requests']}"
    )


def test_unique_ips():
    """Criterion: report states the correct number of unique client IPs (3)."""
    data = json.loads(REPORT.read_text())
    assert "unique_ips" in data, "missing key: unique_ips"
    assert data["unique_ips"] == EXPECTED["unique_ips"], (
        f"unique_ips: expected {EXPECTED['unique_ips']}, got {data['unique_ips']}"
    )


def test_top_path():
    """Criterion: report identifies the most-requested path (/index.html)."""
    data = json.loads(REPORT.read_text())
    assert "top_path" in data, "missing key: top_path"
    assert data["top_path"] == EXPECTED["top_path"], (
        f"top_path: expected {EXPECTED['top_path']}, got {data['top_path']}"
    )