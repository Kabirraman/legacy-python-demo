from typing import List, Dict, Optional
import os


def reverse_items(items: List[int]) -> List[int]:
    return items[::-1]


def greet(name: str) -> str:
    return "Hello, {}!".format(name)


def get_user(name: str, age: int) -> Dict[str, object]:
    return {
        "name": name,
        "age": age
    }


def get_value(value: Optional[str] = None):
    return value


def read_file(path):
    with open(path, "r") as file:
        return file.read()


def join_path(directory, filename):
    return os.path.join(directory, filename)


def calculate_squares(numbers):
    result = []

    for number in numbers:
        result.append(number ** 2)

    return result
