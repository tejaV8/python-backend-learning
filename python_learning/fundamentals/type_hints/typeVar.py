from typing import TypeVar

T = TypeVar("T")


def get_first(items: list[T]) -> T:
    return items[-1]


print(get_first([10, 20, 30]))
print(get_first(["Python", "Java", "C++"]))
