"""Модуль генераторов для работы с массивами транзакций."""

from collections.abc import Iterator
from typing import Any


def filter_by_currency(
    transactions: list[dict[str, Any]], currency_code: str
) -> Iterator[dict[str, Any]]:
    """Возвращает итератор транзакций с заданным кодом валюты.

    :param transactions: список словарей с транзакциями
    :param currency_code: код валюты для фильтрации (например, "USD")
    :return: итератор по транзакциям с указанной валютой
    """
    for transaction in transactions:
        currency = transaction.get("operationAmount", {}).get("currency", {})
        if currency.get("code") == currency_code:
            yield transaction


def transaction_descriptions(
    transactions: list[dict[str, Any]],
) -> Iterator[str]:
    """Возвращает итератор описаний транзакций.

    :param transactions: список словарей с транзакциями
    :return: итератор строк-описаний
    """
    for transaction in transactions:
        description = transaction.get("description")
        if description is not None:
            yield description


def card_number_generator(start: int, stop: int) -> Iterator[str]:
    """Генерирует номера карт в формате 'XXXX XXXX XXXX XXXX'.

    :param start: начальное значение диапазона (включительно)
    :param stop: конечное значение диапазона (включительно)
    :return: итератор отформатированных номеров карт
    """
    for number in range(start, stop + 1):
        raw = str(number).zfill(16)
        yield f"{raw[0:4]} {raw[4:8]} {raw[8:12]} {raw[12:16]}"
