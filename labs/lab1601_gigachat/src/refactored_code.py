"""Отрефакторенный вариант `bad_code.py`."""

from __future__ import annotations


DEFAULT_LIMIT = 100
USERS = {
    1: "Alice",
    2: "Bob",
}


class UserNotFoundError(LookupError):
    """Исключение для ситуации, когда пользователь не найден."""


def add_numbers(left: float, right: float) -> float:
    """Возвращает сумму двух чисел."""
    return left + right


def calculate_half_adjusted(multiplier: float, value: float, offset: float) -> float:
    """Умножает два числа, прибавляет смещение и делит результат пополам."""
    return (multiplier * value + offset) / 2


def process_numbers(numbers: list[int]) -> list[int]:
    """Удваивает четные числа и утраивает нечетные."""
    return [number * 2 if number % 2 == 0 else number * 3 for number in numbers]


def get_user(user_id: int) -> str:
    """Возвращает имя пользователя по идентификатору."""
    try:
        return USERS[user_id]
    except KeyError as exc:
        raise UserNotFoundError(f"User with id={user_id} not found") from exc

