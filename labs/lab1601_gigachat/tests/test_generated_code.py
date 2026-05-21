import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from generated_code import sort_by_key, validate_email  # noqa: E402


def test_validate_email_accepts_valid_address():
    assert validate_email("user.name@example.com")


def test_validate_email_rejects_invalid_address():
    assert not validate_email("bad@@example")


def test_sort_by_key_orders_rows():
    rows = [{"name": "b", "score": 2}, {"name": "a", "score": 1}]
    assert sort_by_key(rows, "score")[0]["name"] == "a"

