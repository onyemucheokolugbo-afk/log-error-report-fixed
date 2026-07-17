import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
EXPECTED_REPORT = {
    "total_requests": 6,
    "unique_ips": 3,
    "top_path": "/index.html",
}


def load_report() -> dict:
    assert REPORT_PATH.is_file(), "Missing required artifact: /app/report.json"
    try:
        report = json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise AssertionError("/app/report.json is not valid JSON") from exc
    assert isinstance(report, dict), "The report must be a JSON object"
    return report


def test_report_has_exact_schema() -> None:
    """The report contains exactly the three documented keys."""
    report = load_report()
    assert set(report) == set(EXPECTED_REPORT)


def test_report_value_types() -> None:
    """Each report value uses the documented JSON type."""
    report = load_report()
    assert type(report["total_requests"]) is int
    assert type(report["unique_ips"]) is int
    assert type(report["top_path"]) is str


def test_total_requests() -> None:
    """The report counts every non-empty request line."""
    assert load_report()["total_requests"] == EXPECTED_REPORT["total_requests"]


def test_unique_ips() -> None:
    """The report counts distinct client IP addresses."""
    assert load_report()["unique_ips"] == EXPECTED_REPORT["unique_ips"]


def test_top_path() -> None:
    """The report identifies the most frequently requested path."""
    assert load_report()["top_path"] == EXPECTED_REPORT["top_path"]
