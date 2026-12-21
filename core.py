"""Модели и базовые данные WarrantyBox."""

from __future__ import annotations

from typing import Any
import datetime
import random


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


def sample_records(
    records: list,
    count: int = 3,
    seed: int | None = None,
) -> list:
    """Создаёт случайную выборку записей из ``records``.

    Выборка воспроизводима при фиксированном ``seed`` и сохраняет порядок
    исходного списка.

    Параметры
    ----------
    records:
        Итоговый список записей для выборки.

    count:
        Размер выборки. По умолчанию ``3``.

    seed:
        Начальное значение генератора случайных чисел. По умолчанию ``None``
        (случайная выборка).

    Возвращает
    ----------
    list:
        Список из ``count`` записей, отобранных случайным образом.

    Исключения
    ----------
    TypeError
        Если ``records`` не является ``list``.

    ValueError
        Если ``count`` меньше нуля или больше длины ``records``.

    Примеры
    ----------
    >>> sample_records([1, 2, 3, 4], count=2, seed=42)
    [1, 4]
    """
    if not isinstance(records, list):
        raise TypeError(
            f"sample_records ожидает list, а получил: {type(records).__name__}"
        )

    if not isinstance(count, int) or isinstance(count, bool) or count < 0:
        raise ValueError(f"count должен быть неотрицательным целым, а получен: {count!r}")

    if count > len(records):
        raise ValueError(
            f"count ({count}) превышает длину records ({len(records)})"
        )

    if seed is None:
        return records[:]

    rng = random.Random(seed)
    return [records[i] for i in range(len(records)) if rng.random() < count / len(records)]


def due_soon(records: list, days: int = 7) -> list:
    """Возвращает записи, срок действия гарантии которых наступит скоро.

    Срок считается наступившим, если он начинается не позже ``days`` дней
    с момента "сегодня" и не в прошлом. Начало срока — это дата покупки
    плюс ``warranty_months`` месяцев.

    Параметры
    ----------
    records:
        Итоговый список записей для проверки.

    days:
        Окно в днях, в течение которого срок должен наступить. По умолчанию
        ``7``.

    Возвращает
    ----------
    list:
        Отфильтрованный список записей, срок которых наступает скоро.

    Исключения
    ----------
    TypeError
        Если ``records`` не является ``list``.

    ValueError
        Если ``days`` меньше нуля или больше ``RECORD_FIELDS`` не является
        ``tuple``.

    Примеры
    ----------
    >>> import datetime
    >>> today = datetime.date.today()
    >>> records = [{"item": "Телефон", "purchased": str(today), "warranty_months": 1, "store": "М"}]
    >>> due_soon(records, days=30)
    [{'item': 'Телефон', 'purchased': ..., 'warranty_months': 1, 'store': 'М'}]
    """
    if not isinstance(records, list):
        raise TypeError(
            f"due_soon ожидает list, а получил: {type(records).__name__}"
        )

    if not isinstance(days, int) or isinstance(days, bool) or days < 0:
        raise ValueError(f"days должен быть неотрицательным целым, а получен: {days!r}")

    today = datetime.date.today()
    result = []

    for record in records:
        if not isinstance(record, dict):
            raise TypeError(
                f"Запись должна быть dict, а получена: {type(record).__name__}"
            )

        try:
            start = datetime.date.fromisoformat(record["purchased"])
            months = int(record["warranty_months"])
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError(
                f"Недопустимые данные в записи: {exc}"
            ) from exc

        end = start + datetime.timedelta(days=365 * months // 12)

        if today <= end <= today + datetime.timedelta(days=days):
            result.append(record)

    return result
