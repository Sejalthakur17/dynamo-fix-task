import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

def test_report_exists():
    """Criterion 1: /app/report.json exists and is valid JSON."""
    assert REPORT_PATH.exists(), "no report.json found"
    data = json.loads(REPORT_PATH.read_text())
    assert isinstance(data, dict), "report.json must be a JSON object"

def test_total_requests():
    """Criterion 2: total_requests equals 6."""
    data = json.loads(REPORT_PATH.read_text())
    assert data.get("total_requests") == 6, \
        f"expected total_requests=6, got {data.get('total_requests')}"

def test_unique_ips():
    """Criterion 3: unique_ips equals 3."""
    data = json.loads(REPORT_PATH.read_text())
    assert data.get("unique_ips") == 3, \
        f"expected unique_ips=3, got {data.get('unique_ips')}"

def test_top_path():
    """Criterion 4: top_path is /index.html."""
    data = json.loads(REPORT_PATH.read_text())
    assert data.get("top_path") == "/index.html", \
        f"expected top_path='/index.html', got {data.get('top_path')}"