# Задача 2: Список покупок

**Студент:** Басацкая В.

**Постановка задачи (скопирована из списка):** Напишите тесты и измерьте покрытие для модуля ниже.

```python
# main.py
from typing import Dict, List, Tuple


def add_item(items: List[Dict[str, float]], name: str, price: float) -> None:
    if price < 0:
        raise ValueError("price must be >= 0")
    items.append({"name": name, "price": price})


def remove_item(items: List[Dict[str, float]], name: str) -> bool:
    for i, item in enumerate(items):
        if item["name"] == name:
            items.pop(i)
            return True
    return False


def total(items: List[Dict[str, float]]) -> float:
    return sum(item["price"] for item in items)


def most_expensive(items: List[Dict[str, float]]) -> Tuple[str, float]:
    if not items:
        raise ValueError("empty list")
    best = max(items, key=lambda x: x["price"])
    return best["name"], best["price"]


def find_by_substring(items: List[Dict[str, float]], query: str) -> List[str]:
    q = query.lower()
    return [item["name"] for item in items if q in item["name"].lower()]
```

Публичное поведение функций не изменено: `main.py` скопирован из постановки дословно.

## Структура репозитория

| Файл | Содержание |
|---|---|
| `main.py` | Выданный модуль с пятью публичными функциями |
| `tests/test_main.py` | 25 юнит-тестов на `pytest` |
| `pytest.ini` | `testpaths = tests`, `pythonpath = .`, тихий вывод |
| `requirements.txt` | `pytest`, `pytest-cov` |
| `.gitignore` | Исключает `.venv`, кэши и отчёты покрытия |

## Установка зависимостей

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux / macOS:
source .venv/bin/activate

python -m pip install -r requirements.txt
```

## Как запустить тесты

```bash
python -m pytest
```

Ожидаемый результат:

```text
.........................                                                [100%]
25 passed in 0.05s
```

## Как получить отчёт о покрытии

Терминальный отчёт с непокрытыми строками и ветвлениями:

```bash
python -m pytest --cov=main --cov-branch --cov-report=term-missing
```

Фактический результат запуска (Python 3.12.10):

```text
Name      Stmts   Miss Branch BrPart  Cover   Missing
-----------------------------------------------------
main.py      21      0      8      0   100%
-----------------------------------------------------
TOTAL        21      0      8      0   100%
25 passed in 0.25s
```

HTML-отчёт (удобно смотреть в браузере):

```bash
python -m pytest --cov=main --cov-report=html
# открыть htmlcov/index.html
```

Альтернатива через `coverage.py` напрямую:

```bash
python -m coverage run -m pytest
python -m coverage report -m
```

## Что проверяют тесты

| Функция | Позитивные случаи | Граничные / ошибки |
|---|---|---|
| `add_item` | Добавление в пустой и непустой список, возврат `None` | `price = 0` принимается; `price < 0` → `ValueError` и список не меняется (3 значения) |
| `remove_item` | Удаление существующего товара, `True` | Дубликат удаляется только первый раз; отсутствующее имя → `False`; пустой список; регистрозависимое сравнение |
| `total` | Сумма трёх цен, дробные копейки (`approx`) | Пустой список → `0`; нулевая цена в корзине |
| `most_expensive` | Максимальный товар, один товар | Пустой список → `ValueError("empty list")`; равные цены → первый по порядку |
| `find_by_substring` | Кириллица и латиница без учёта регистра, часть слова | Пустой запрос → все имена; пустой список; совпадений нет → `[]` |

**Итог:** 25 тестов проходят, покрытие `main.py` — **100 % строк и 100 % ветвлений** (ориентир ≥ 90 % превышен).
