"""Модуль декоратора логирования."""

import functools
import sys
from typing import Callable, Optional, ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")


def log(
    filename: Optional[str] = None,
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Логирует выполнение функции.

    Args:
        filename: Имя файла для логов. Если None — вывод в консоль.

    Returns:
        Декорированная функция.
    """

    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            try:
                result = func(*args, **kwargs)
            except Exception as exc:
                message = (
                    f"{func.__name__} error: {type(exc).__name__}. "
                    f"Inputs: {args}, {kwargs}"
                )
                _write_log(message, filename)
                raise
            else:
                _write_log(f"{func.__name__} ok", filename)
                return result

        return wrapper

    return decorator


def _write_log(message: str, filename: Optional[str]) -> None:
    """Пишет сообщение в файл или консоль.

    Args:
        message: Текст сообщения.
        filename: Путь к файлу или None для консоли.
    """
    if filename is None:
        print(message, file=sys.stdout)
    else:
        with open(filename, "a", encoding="utf-8") as f:
            f.write(message + "\n")
