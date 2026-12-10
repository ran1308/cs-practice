"""Практика lab07. Форматы хранения данных: CSV, JSON и учебный YAML."""

import json


def _scalar(value: str):
    """Преобразует скаляр из учебного YAML в int, float, bool или str."""
    value = value.strip()
    lowered = value.lower()
    if lowered in ("true", "yes"):
        return True
    if lowered in ("false", "no"):
        return False
    try:
        return int(value)
    except ValueError:
        pass
    try:
        return float(value)
    except ValueError:
        return value


def csv_to_records(text: str) -> list[dict]:
    """Разбирает CSV с заголовком в список словарей.

    Разделитель — запятая, первая строка — заголовок. Значения остаются
    строками; пробелы вокруг заголовков и значений отбрасываются.
    """
    if text.startswith("\ufeff"):
        text = text[1:]

    lines = [line for line in text.splitlines() if line.strip()]
    if not lines:
        return []

    header = [name.strip() for name in lines[0].split(",")]
    records = []
    for line in lines[1:]:
        values = [value.strip() for value in line.split(",")]
        record = {}
        for index, name in enumerate(header):
            record[name] = values[index] if index < len(values) else ""
        records.append(record)
    return records


def parse_settings(lines: list[str]) -> dict:
    """Разбирает учебное подмножество YAML.

    Поддерживаются пары «ключ: значение», списки через «- » и комментарии
    после «#». Вложенность не поддерживается.
    """
    settings = {}
    current_list = None

    for raw_line in lines:
        line = raw_line.split("#", 1)[0].strip()
        if not line:
            continue

        if line.startswith("-"):
            if current_list is not None:
                current_list.append(_scalar(line[1:]))
            continue

        if ":" not in line:
            continue

        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()

        if value == "":
            current_list = []
            settings[key] = current_list
        else:
            settings[key] = _scalar(value)
            current_list = None

    return settings


def merge_by_key(rows: list[dict], extra: dict, key: str = "id") -> list[dict]:
    """Дополняет записи сведениями из справочника по значению ключа key.

    Поля самой записи важнее полей справочника, а записи без пары
    остаются как есть.
    """
    result = []
    for row in rows:
        if key in row and row[key] in extra:
            result.append({**extra[row[key]], **row})
        else:
            result.append(dict(row))
    return result


def records_to_json(records: list[dict]) -> str:
    """Сериализует список словарей в JSON.

    Отступ — два пробела, ключи отсортированы по алфавиту, кириллица
    не экранируется.
    """
    return json.dumps(records, ensure_ascii=False, indent=2, sort_keys=True)
