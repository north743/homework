"""Модуль утилит для работы с данными финансовых транзакций."""

import json
from pathlib import Path
from typing import Any


def load_transactions(file_path: str | Path) -> list[dict[str, Any]]:
    """Читает JSON-файл и возвращает список словарей с транзакциями.

    Args:
        file_path: Путь к JSON-файлу.

    Returns:
        Список словарей с данными о транзакциях.
        Пустой список, если файл не найден, пуст или содержит не список.
    """
    path = Path(file_path)
    if not path.exists():
        return []

    try:
        with path.open("r", encoding="utf-8") as f:
            data = json.load(f)
    except (json.JSONDecodeError, OSError):
        return []

    if not isinstance(data, list):
        return []

    return data
