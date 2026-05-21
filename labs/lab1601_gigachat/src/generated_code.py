"""Сгенерированные функции для лабораторной работы GigaChat."""

from __future__ import annotations

import functools
import re
import time
from collections.abc import Callable, Iterable
from typing import Any, TypeVar


EMAIL_RE = re.compile(r"^[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+$")
T = TypeVar("T")


def validate_email(email: str) -> bool:
    """Проверяет корректность email-адреса и наличие доменной зоны."""
    if not isinstance(email, str):
        raise TypeError("email must be a string")
    normalized = email.strip()
    if len(normalized) > 254 or not EMAIL_RE.fullmatch(normalized):
        return False
    local_part, domain = normalized.rsplit("@", 1)
    labels = domain.split(".")
    return bool(local_part) and all(labels) and len(labels[-1]) >= 2


def sort_by_key(data: Iterable[dict[str, Any]], key: str, reverse: bool = False) -> list[dict[str, Any]]:
    """Сортирует список словарей по заданному ключу."""
    if not key:
        raise ValueError("key must not be empty")
    rows = list(data)
    missing = [index for index, row in enumerate(rows) if key not in row]
    if missing:
        raise KeyError(f"key {key!r} is missing in rows: {missing}")
    return sorted(rows, key=lambda row: row[key], reverse=reverse)


def timer(func: Callable[..., T]) -> Callable[..., T]:
    """Декоратор, печатающий время выполнения функции."""

    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> T:
        started_at = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            elapsed = time.perf_counter() - started_at
            print(f"{func.__name__} executed in {elapsed:.6f}s")

    return wrapper

