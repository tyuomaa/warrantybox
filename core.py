"""Модели и базовые данные WarrantyBox."""

from __future__ import annotations

from typing import Any

RECORD_FIELDS = ("item", "purchased", "warranty_months", "store")


def demo_records() -> list[dict[str, Any]]:
    """Демонстрационные записи проекта."""
    return [
        {"item": "Пример 1", "purchased": "2026-12-21", "warranty_months": 1, "store": "Пример 1"},
        {"item": "Пример 2", "purchased": "2026-12-22", "warranty_months": 2, "store": "Пример 2"}
    ]


def parse_bool(value: Any) -> bool:
    """Парсит логические значения из строки, числа или булева аргумента.

    Признаками истинности служат: "да", "true", "1" (в любом регистре и
    без учёта пробелов вокруг). Признаками ложности — "нет", "false", "0",
    пустая строка и ``None``.

    Параметры
    ----------
    value:
        Аргумент для интерпретации. Может быть ``bool``, ``str`` или
        ``int``.

    Возвращает
    ----------
    bool:
        ``True`` или ``False`` в зависимости от содержимого ``value``.

    Примеры
    ----------
    >>> parse_bool("да")
    True
    >>> parse_bool("0")
    False
    >>> parse_bool("")
    False
    """
    if isinstance(value, bool):
        return value

    if isinstance(value, int):
        if value == 1:
            return True
        if value == 0:
            return False
        raise ValueError(f"Недопустимое числовое значение для parse_bool: {value!r}")

    if isinstance(value, str):
        text = value.strip().lower()
        if text == "":
            return False
        if text in ("да", "true"):
            return True
        if text in ("нет", "false"):
            return False
        raise ValueError(f"Не распознанный текст для parse_bool: {value!r}")

    raise TypeError(
        f"parse_bool ожидает bool, str или int, а получил: {type(value).__name__}"
    )
