"""Тесты для функции load_transactions."""

import json
from pathlib import Path

from src.utils.utils import load_transactions


def test_load_valid_json(tmp_path: Path) -> None:
    """Читает корректный JSON-список."""
    file = tmp_path / "ops.json"
    file.write_text(json.dumps([{"id": 1}, {"id": 2}]), encoding="utf-8")
    assert load_transactions(file) == [{"id": 1}, {"id": 2}]


def test_load_empty_file(tmp_path: Path) -> None:
    """Пустой файл → пустой список."""
    file = tmp_path / "empty.json"
    file.write_text("", encoding="utf-8")
    assert load_transactions(file) == []


def test_load_not_a_list(tmp_path: Path) -> None:
    """JSON-объект вместо списка → пустой список."""
    file = tmp_path / "dict.json"
    file.write_text('{"key": "value"}', encoding="utf-8")
    assert load_transactions(file) == []


def test_load_missing_file() -> None:
    """Несуществующий файл → пустой список."""
    assert load_transactions("nonexistent.json") == []