"""Тесты для модуля generators."""

import pytest

from src.generators import (
    card_number_generator,
    filter_by_currency,
    transaction_descriptions,
)


def test_filter_by_currency_returns_iterator(sample_transactions: list[dict]) -> None:
    """Функция возвращает итератор."""
    result = filter_by_currency(sample_transactions, "USD")
    assert hasattr(result, "__iter__")
    assert hasattr(result, "__next__")


def test_filter_by_currency_usd(sample_transactions: list[dict]) -> None:
    """Возвращает только USD-транзакции в правильном порядке."""
    result = list(filter_by_currency(sample_transactions, "USD"))
    assert len(result) == 3
    assert all(t["operationAmount"]["currency"]["code"] == "USD" for t in result)
    assert [t["id"] for t in result] == [939719570, 142264268, 895315941]


def test_filter_by_currency_rub(sample_transactions: list[dict]) -> None:
    """Корректно фильтрует RUB."""
    result = list(filter_by_currency(sample_transactions, "RUB"))
    assert len(result) == 2
    assert [t["id"] for t in result] == [873106923, 594226727]


@pytest.mark.parametrize(
    "currency,expected_ids",
    [
        ("USD", [939719570, 142264268, 895315941]),
        ("RUB", [873106923, 594226727]),
        ("EUR", []),
    ],
)
def test_filter_by_currency_parametrized(
    sample_transactions: list[dict], currency: str, expected_ids: list[int]
) -> None:
    """Параметризация по разным валютам, включая отсутствующую."""
    result = [t["id"] for t in filter_by_currency(sample_transactions, currency)]
    assert result == expected_ids


def test_filter_by_currency_empty_list(empty_transactions: list[dict]) -> None:
    """Пустой список не вызывает ошибки — итератор пуст."""
    assert list(filter_by_currency(empty_transactions, "USD")) == []


def test_filter_by_currency_no_matching(sample_transactions: list[dict]) -> None:
    """Валюта, которой нет в данных, даёт пустой результат."""
    assert list(filter_by_currency(sample_transactions, "GBP")) == []


def test_filter_by_currency_missing_currency_key() -> None:
    """Транзакции без operationAmount/currency не падают."""
    txs = [{"id": 1}, {"id": 2, "operationAmount": {}}]
    assert list(filter_by_currency(txs, "USD")) == []


def test_transaction_descriptions_order(sample_transactions: list[dict]) -> None:
    """Описания идут в том же порядке."""
    expected = [
        "Перевод организации",
        "Перевод со счета на счет",
        "Перевод со счета на счет",
        "Перевод с карты на карту",
        "Перевод организации",
    ]
    assert list(transaction_descriptions(sample_transactions)) == expected


def test_transaction_descriptions_is_generator(sample_transactions: list[dict]) -> None:
    """Функция возвращает генератор (yield)."""
    gen = transaction_descriptions(sample_transactions)
    assert next(gen) == "Перевод организации"
    assert next(gen) == "Перевод со счета на счет"


def test_transaction_descriptions_empty(empty_transactions: list[dict]) -> None:
    """Пустой список даёт пустой итератор."""
    assert list(transaction_descriptions(empty_transactions)) == []


@pytest.mark.parametrize(
    "n,expected",
    [
        (1, "Перевод организации"),
        (2, "Перевод со счета на счет"),
        (4, "Перевод с карты на карту"),
    ],
)
def test_transaction_descriptions_by_index(
    sample_transactions: list[dict], n: int, expected: str
) -> None:
    """Параметризация по индексам."""
    gen = transaction_descriptions(sample_transactions)
    value = None
    for _ in range(n):
        value = next(gen)
    assert value == expected


def test_card_number_generator_range_1_5() -> None:
    """Диапазон 1..5 из примера задания."""
    expected = [
        "0000 0000 0000 0001",
        "0000 0000 0000 0002",
        "0000 0000 0000 0003",
        "0000 0000 0000 0004",
        "0000 0000 0000 0005",
    ]
    assert list(card_number_generator(1, 5)) == expected


@pytest.mark.parametrize(
    "start,stop,expected_first,expected_last,expected_len",
    [
        (1, 1, "0000 0000 0000 0001", "0000 0000 0000 0001", 1),
        (1, 5, "0000 0000 0000 0001", "0000 0000 0000 0005", 5),
        (9998, 9999, "0000 0000 0000 9998", "0000 0000 0000 9999", 2),
        (
            9999999999999999,
            9999999999999999,
            "9999 9999 9999 9999",
            "9999 9999 9999 9999",
            1,
        ),
    ],
)
def test_card_number_generator_parametrized(
    start: int,
    stop: int,
    expected_first: str,
    expected_last: str,
    expected_len: int,
) -> None:
    """Границы диапазона и длина."""
    result = list(card_number_generator(start, stop))
    assert result[0] == expected_first
    assert result[-1] == expected_last
    assert len(result) == expected_len


def test_card_number_generator_format() -> None:
    """Формат XXXX XXXX XXXX XXXX."""
    for card in card_number_generator(1, 20):
        parts = card.split(" ")
        assert len(parts) == 4
        assert all(len(p) == 4 and p.isdigit() for p in parts)
        assert len(card) == 19


def test_card_number_generator_stop_less_than_start() -> None:
    """Если stop < start — пустой итератор."""
    assert list(card_number_generator(5, 1)) == []


def test_card_number_generator_is_generator() -> None:
    """Возвращает генератор, а не список."""
    gen = card_number_generator(1, 3)
    assert next(gen) == "0000 0000 0000 0001"
    assert next(gen) == "0000 0000 0000 0002"
