def greet(name: str) -> str:
    return f"Hello {name}"


def is_adult(age: int) -> bool:
    return age >= 18


def display(name: str) -> None:
    print(name)


print(greet("teja"))
print(is_adult(19))
display("teja")
