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
