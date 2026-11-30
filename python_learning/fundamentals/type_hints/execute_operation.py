from collections.abc import Callable

def execute_operation(a: int, b: int, func: Callable[[int, int], int]) -> int:
    return func(a,b)

def add(a: int, b: int) -> int:
    return a+b

def mul(a: int, b: int) -> int:
    return a*b

def sub(a: int, b: int) -> int:
    return a-b

print(execute_operation(10, 20, add))
print(execute_operation(10, 20, sub))
print(execute_operation(10, 20, mul))
