from typing import TypeVar

T = TypeVar("T")

def get_last(items: list[T]) -> T:
    return items[-1]


print(get_last([10,20,30]))
print(get_last(['Java', 'Python', 'C++']))
