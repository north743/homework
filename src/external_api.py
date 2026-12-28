"""Модуль для конвертации валют через внешний API."""

import os
from typing import Any

import requests
from dotenv import load_dotenv

load_dotenv()

API_URL = "https://api.apilayer.net/exchangerate/convert"


def _extract_amount(transaction: dict[str, Any]) -> float:
    """Извлекает сумму из транзакции."""
    if "amount" in transaction:
        return float(transaction["amount"])
    return float(transaction["operationAmount"]["amount"])


def _extract_currency(transaction: dict[str, Any]) -> str:
    """Извлекает код валюты из транзакции."""
    if "currency" in transaction:
        return str(transaction["currency"])
    return str(transaction["operationAmount"]["currency"]["code"])


def convert_to_rub(transaction: dict[str, Any]) -> float:
    """Конвертирует сумму транзакции в рубли.

    Если валюта транзакции RUB, возвращает сумму как есть.
    Если USD или EUR, запрашивает курс через внешний API.

    Args:
        transaction: Словарь с данными о транзакции.
            Ожидаются ключи 'amount' и 'currency' (или 'operationAmount').

    Returns:
        Сумма транзакции в рублях (float).
    """
    amount = _extract_amount(transaction)
    currency = _extract_currency(transaction)

    if currency == "RUB":
        return float(amount)

    api_key = os.getenv("APILAYER_API_KEY")
    if not api_key:
        raise ValueError("APILAYER_API_KEY не задан в .env")

    params: dict[str, str | int | float] = {
        "access_key": api_key,
        "from": currency,
        "to": "RUB",
        "amount": amount,
    }
    response = requests.get(API_URL, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()
    return float(data["result"])
