import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from refactored_code import (  # noqa: E402
    UserNotFoundError,
    add_numbers,
    calculate_half_adjusted,
    get_user,
    process_numbers,
)


def test_add_numbers():
    assert add_numbers(2, 3) == 5


def test_calculate_half_adjusted():
    assert calculate_half_adjusted(2, 4, 2) == 5


def test_process_numbers():
    assert process_numbers([1, 2, 3, 4]) == [3, 4, 9, 8]


def test_get_user():
    assert get_user(1) == "Alice"


def test_get_user_not_found():
    with pytest.raises(UserNotFoundError):
        get_user(999)

