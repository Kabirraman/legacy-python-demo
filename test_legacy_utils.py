from legacy_utils import (
    reverse_items,
    greet,
    get_user,
    get_value,
    calculate_squares,
)


def test_reverse():
    assert reverse_items([1, 2, 3]) == [3, 2, 1]


def test_empty_list():
    assert reverse_items([]) == []


def test_greet():
    assert greet("Aman") == "Hello, Aman!"


def test_get_user():
    assert get_user("Aman", 22) == {
        "name": "Aman",
        "age": 22
    }


def test_optional_value():
    assert get_value() is None


def test_squares():
    assert calculate_squares([1, 2, 3]) == [1, 4, 9]
