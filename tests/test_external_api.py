"""Тесты для функции convert_to_rub."""

from unittest.mock import Mock, patch

from src.external_api import convert_to_rub


def test_rub_transaction() -> None:
    """Транзакция в RUB возвращается без обращения к API."""
    transaction = {"amount": 1000, "currency": "RUB"}
    assert convert_to_rub(transaction) == 1000.0


@patch("src.external_api.requests.get")
@patch("src.external_api.os.getenv", return_value="test-key")
def test_usd_transaction(mock_getenv: Mock, mock_get: Mock) -> None:
    """Транзакция в USD конвертируется через API."""
    mock_response = Mock()
    mock_response.json.return_value = {"result": 9250.0}
    mock_response.raise_for_status = Mock()
    mock_get.return_value = mock_response

    transaction = {"amount": 100, "currency": "USD"}
    assert convert_to_rub(transaction) == 9250.0
    mock_get.assert_called_once()
    mock_getenv.assert_called_once_with("APILAYER_API_KEY")


@patch("src.external_api.requests.get")
@patch("src.external_api.os.getenv", return_value="test-key")
def test_eur_transaction_nested_format(mock_getenv: Mock, mock_get: Mock) -> None:
    """Транзакция в формате operationAmount конвертируется."""
    mock_response = Mock()
    mock_response.json.return_value = {"result": 10500.0}
    mock_response.raise_for_status = Mock()
    mock_get.return_value = mock_response

    transaction = {
        "operationAmount": {
            "amount": "100",
            "currency": {"code": "EUR"},
        }
    }
    assert convert_to_rub(transaction) == 10500.0
    mock_getenv.assert_called_once_with("APILAYER_API_KEY")