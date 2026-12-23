# Bank Operations Widget

Виджет для работы с банковскими операциями клиента: фильтрация и сортировка
списка операций по статусу и дате.

## Цель проекта

Учебный проект по разработке виджета банковских операций с соблюдением
GitFlow, PEP 8, атомарных коммитов и код-ревью через pull request.

## Требования

- Python 3.10+
- pip (в Windows вызывается как `py -m pip`)

## Установка

1. Клонируйте репозиторий:

   ```bash
   git clone https://github.com/north743/bank-operations-widget.git
   cd bank-operations-widgetЫ
   ## Модуль `generators`

Модуль `src/generators.py` содержит генераторы для потоковой обработки
больших массивов транзакций.

### `filter_by_currency(transactions, currency_code)`

Возвращает итератор транзакций с заданным кодом валюты.

```python
from src.generators import filter_by_currency

usd = filter_by_currency(transactions, "USD")
print(next(usd))
```

### `transaction_descriptions(transactions)`

Генератор описаний транзакций по очереди.

```python
from src.generators import transaction_descriptions

for desc in transaction_descriptions(transactions):
    print(desc)
```

### `card_number_generator(start, stop)`

Генератор номеров карт `XXXX XXXX XXXX XXXX` в диапазоне `start..stop`.

```python
from src.generators import card_number_generator

for number in card_number_generator(1, 5):
    print(number)
# 0000 0000 0000 0001
# 0000 0000 0000 0002
# 0000 0000 0000 0003
# 0000 0000 0000 0004
# 0000 0000 0000 0005
```
## Декоратор log

Модуль `src.decorators.log` содержит декоратор `log` для логирования вызовов функций.

### Использование

```python
from src.decorators.log import log

@log(filename="mylog.txt")
def my_function(x, y):
    return x + y