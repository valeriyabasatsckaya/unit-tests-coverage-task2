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
