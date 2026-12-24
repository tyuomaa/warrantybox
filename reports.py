from datetime import date


def filter_by_date(records, start, end) -> list:
    """Возвращает записи, чьи гарантийные периоды лежат в заданном диапазоне дат.

    Для каждой записи берётся период действия гарантии, определяемый полями
    ``start`` (дата покупки) и ``end`` (дата окончания гарантии). Запись
    включается в результат, если её гарантийный период пересекается с
    запрашиваемым диапазоном ``[start, end]``.

    Период вычисляется как ``end = start + 12 месяцев``: для дат без
    суточной части берётся 1-е число текущего месяца (год + 1), для дат с
    суточной частью — тот же день в следующем году.

    Аргументы
    ---------
    records : list
        Итерруемый коллек записей с полями ``start`` и ``end``.
    start : datetime.date или datetime.datetime
        Начало интересующего диапазона дат.
    end : datetime.date или datetime.datetime
        Конец интересующего диапазона дат.

    Возвращает
    ----------
    list
        Отфильтрованные записи, чьи гарантийные периоды пересекаются с
        диапазоном ``[start, end]``.

    Raises
    ------
    TypeError
        Если ``start`` или ``end`` не являются датами/моментами времени.
    ValueError
        Если ``start`` позже ``end``.
    """
    from datetime import date, datetime, timedelta

    if not isinstance(start, (date, datetime)):
        raise TypeError("start должен быть datetime.date или datetime.datetime")
    if not isinstance(end, (date, datetime)):
        raise TypeError("end должен быть datetime.date или datetime.datetime")
    if start > end:
        raise ValueError("start не может быть позже end")

    lower = start if start < end else end
    upper = end if start < end else start

    def period_guarantee(record):
        if not isinstance(record, dict) or "start" not in record or "end" not in record:
            raise TypeError("запись должна быть dict с полями 'start' и 'end'")
        rec_start, rec_end = record["start"], record["end"]
        if not isinstance(rec_start, (date, datetime)) or not isinstance(rec_end, (date, datetime)):
            raise TypeError("поля 'start' и 'end' должны быть datetime.date или datetime.datetime")
        if rec_start > rec_end:
            raise ValueError("'start' записи не может быть позже 'end'")
        if rec_start.month == 12:
            rec_end = rec_start.replace(year=rec_start.year + 1, month=1, day=rec_start.day,
                                        hour=rec_start.hour, minute=rec_start.minute, second=rec_start.second,
                                        microsecond=rec_start.microsecond)
        else:
            rec_end = rec_start.replace(year=rec_start.year + 1, month=rec_start.month, day=rec_start.day,
                                        hour=rec_start.hour, minute=rec_start.minute, second=rec_start.second,
                                        microsecond=rec_start.microsecond)
        return rec_start, rec_end

    result = []
    for record in records:
        rec_start, rec_end = period_guarantee(record)
        if rec_start <= upper and rec_end >= lower:
            result.append(record)
    return result
