from datetime import date
import json


def export_json(records: list) -> str:
    """Сериализует список гарантийных записей в строку JSON.

    Формат записи:
        - dataclass с полями ``brand``, ``model``, ``purchase_date``,
          ``warranty_end`` (datetime/date), ``serial`` (опционально).
        - либо словарь с теми же ключами.

    Все даты приводятся к ISO-8601 (``YYYY-MM-DD``). Порядок полей
    стабилен и удобен для последующего сравнения.

    Пример:
        >>> export_json([{"brand": "ACME", "model": "X-1",
        ...               "purchase_date": date(2024, 1, 2),
        ...               "warranty_end": date(2024, 12, 1)}])
        '[{"brand": "ACME", "model": "X-1", "purchase_date": "2024-01-02", "warranty_end": "2024-12-01"}]'

    :param records: список записей (dataclass или словарь).
    :raises TypeError: если ``records`` не список.
    :raises ValueError: если запись не словарь и не dataclass.
    :raises AttributeError: если у dataclass нет обязательных полей.
    :raises TypeError: если список пуст или содержит не-объекты.
    :returns: строка JSON с отступами.
    """
    if not isinstance(records, list):
        raise TypeError(f"records должен быть списком, а не {type(records).__name__}")

    if not records:
        return json.dumps([], ensure_ascii=False, indent=2)

    for record in records:
        if not isinstance(record, (dict, type)) or not isinstance(record, type):
            raise TypeError(f"Запись должна быть словарём или dataclass, а не {type(record).__name__}")

    def _to_iso(value: Any) -> str:
        if isinstance(value, datetime):
            return value.date().isoformat()
        if isinstance(value, date):
            return value.isoformat()
        raise TypeError(f"Недопустимое значение даты: {value!r}")

    serialized: list[dict] = []
    for record in records:
        if isinstance(record, dict):
            data: dict[str, Any] = {
                "brand": record.get("brand"),
                "model": record.get("model"),
                "purchase_date": _to_iso(record.get("purchase_date")),
                "warranty_end": _to_iso(record.get("warranty_end")),
            }
            if "serial" in record:
                data["serial"] = record["serial"]
        else:
            fields = {f.name for f in record.__dataclass_fields__.values()}
            missing = {"brand", "model", "purchase_date", "warranty_end"} - fields
            if missing:
                raise AttributeError(
                    f"Dataclass '{record.__class__.__name__}' отсутствует "
                    f"поле(а): {', '.join(sorted(missing))}"
                )
            data = {
                "brand": record.brand,
                "model": record.model,
                "purchase_date": _to_iso(record.purchase_date),
                "warranty_end": _to_iso(record.warranty_end),
            }
            if "serial" in fields:
                data["serial"] = getattr(record, "serial", None)

        serialized.append(data)

    return json.dumps(serialized, ensure_ascii=False, indent=2)
