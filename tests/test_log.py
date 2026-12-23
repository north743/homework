"""Тесты декоратора log."""

import pytest

from src.decorators.log import log


def test_log_console_success(capsys):
    """Успех логируется в консоль."""

    @log()
    def add(x: int, y: int) -> int:
        """Складывает числа."""
        return x + y

    assert add(1, 2) == 3
    assert "add ok" in capsys.readouterr().out


def test_log_console_error(capsys):
    """Ошибка логируется в консоль с входными параметрами."""

    @log()
    def divide(x: int, y: int) -> float:
        """Делит числа."""
        return x / y

    with pytest.raises(ZeroDivisionError):
        divide(10, 0)

    out = capsys.readouterr().out
    assert "divide error: ZeroDivisionError" in out
    assert "Inputs: (10, 0), {}" in out


def test_log_file_success(tmp_path):
    """Успех логируется в файл."""
    log_file = tmp_path / "mylog.txt"

    @log(filename=str(log_file))
    def multiply(x: int, y: int) -> int:
        """Умножает числа."""
        return x * y

    assert multiply(3, 4) == 12
    assert "multiply ok" in log_file.read_text(encoding="utf-8")


def test_log_file_error(tmp_path):
    """Ошибка логируется в файл."""
    log_file = tmp_path / "err.txt"

    @log(filename=str(log_file))
    def fail(a: int, b: str) -> None:
        """Всегда падает."""
        raise ValueError("bad")

    with pytest.raises(ValueError):
        fail(1, "x")

    content = log_file.read_text(encoding="utf-8")
    assert "fail error: ValueError" in content
    assert "Inputs: (1, 'x'), {}" in content


def test_metadata_preserved():
    """Декоратор сохраняет имя и docstring."""

    @log()
    def documented(x: int) -> int:
        """Docstring."""
        return x

    assert documented.__name__ == "documented"
    assert documented.__doc__ == "Docstring."