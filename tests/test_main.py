import pytest

from main import (
    add_item,
    find_by_substring,
    most_expensive,
    remove_item,
    total,
)


def sample_items():
    """Три товара с разными ценами; используется в нескольких тестах."""
    return [
        {"name": "Хлеб", "price": 45.5},
        {"name": "Молоко", "price": 89.0},
        {"name": "Яблоки", "price": 120.0},
    ]


# ---------- add_item ----------

def test_add_item_appends_item_with_name_and_price():
    items = []
    result = add_item(items, "Хлеб", 45.5)
    assert result is None
    assert items == [{"name": "Хлеб", "price": 45.5}]


def test_add_item_keeps_existing_items():
    items = sample_items()
    add_item(items, "Кофе", 300.0)
    assert len(items) == 4
    assert items[-1] == {"name": "Кофе", "price": 300.0}
    assert items[:3] == sample_items()


def test_add_item_accepts_zero_price():
    items = []
    add_item(items, "Пустой пакет", 0.0)
    assert items == [{"name": "Пустой пакет", "price": 0.0}]


@pytest.mark.parametrize("bad_price", [-0.01, -1, -100])
def test_add_item_rejects_negative_price(bad_price):
    items = []
    with pytest.raises(ValueError, match="price must be >= 0"):
        add_item(items, "Хлеб", bad_price)
    assert items == []


# ---------- remove_item ----------

def test_remove_item_deletes_first_match_and_returns_true():
    items = sample_items()
    assert remove_item(items, "Молоко") is True
    assert items == [
        {"name": "Хлеб", "price": 45.5},
        {"name": "Яблоки", "price": 120.0},
    ]


def test_remove_item_removes_only_first_duplicate():
    items = [
        {"name": "Чай", "price": 100.0},
        {"name": "Чай", "price": 200.0},
    ]
    assert remove_item(items, "Чай") is True
    assert items == [{"name": "Чай", "price": 200.0}]


def test_remove_item_returns_false_when_absent():
    items = sample_items()
    assert remove_item(items, "Кофе") is False
    assert items == sample_items()


def test_remove_item_on_empty_list_returns_false():
    assert remove_item([], "Хлеб") is False


def test_remove_item_compares_names_exactly():
    items = [{"name": "Хлеб", "price": 10.0}]
    assert remove_item(items, "хлеб") is False
    assert items == [{"name": "Хлеб", "price": 10.0}]


# ---------- total ----------

def test_total_sums_all_prices():
    assert total(sample_items()) == pytest.approx(254.5)


def test_total_of_empty_list_is_zero():
    assert total([]) == 0


def test_total_includes_zero_price_items():
    items = [
        {"name": "Пакет", "price": 0.0},
        {"name": "Хлеб", "price": 10.0},
    ]
    assert total(items) == 10.0


def test_total_with_floating_point_prices():
    items = [
        {"name": "Яблоки", "price": 0.1},
        {"name": "Груши", "price": 0.2},
    ]
    assert total(items) == pytest.approx(0.3)


# ---------- most_expensive ----------

def test_most_expensive_returns_name_and_price():
    assert most_expensive(sample_items()) == ("Яблоки", 120.0)


def test_most_expensive_with_single_item():
    items = [{"name": "Чай", "price": 50.0}]
    assert most_expensive(items) == ("Чай", 50.0)


def test_most_expensive_tie_returns_first_occurrence():
    items = [
        {"name": "Чай", "price": 100.0},
        {"name": "Кофе", "price": 100.0},
    ]
    assert most_expensive(items) == ("Чай", 100.0)


def test_most_expensive_empty_list_raises():
    with pytest.raises(ValueError, match="empty list"):
        most_expensive([])


# ---------- find_by_substring ----------

def test_find_by_substring_is_case_insensitive():
    assert find_by_substring(sample_items(), "мо") == ["Молоко"]


def test_find_by_substring_works_with_latin_names():
    items = [{"name": "Milk", "price": 1.0}]
    assert find_by_substring(items, "milk") == ["Milk"]


def test_find_by_substring_empty_query_matches_everything():
    assert find_by_substring(sample_items(), "") == ["Хлеб", "Молоко", "Яблоки"]


def test_find_by_substring_returns_empty_when_nothing_matches():
    assert find_by_substring(sample_items(), "рыба") == []


def test_find_by_substring_on_empty_list():
    assert find_by_substring([], "хлеб") == []


def test_find_by_substring_matches_part_of_word():
    items = [
        {"name": "Зелёный чай", "price": 200.0},
        {"name": "Чай чёрный", "price": 210.0},
    ]
    assert find_by_substring(items, "чай") == ["Зелёный чай", "Чай чёрный"]
