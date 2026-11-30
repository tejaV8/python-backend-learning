from functools import wraps


def validate_positive(func):

    @wraps(func)
    def wrapper(*args, **kwargs):
        all_values = list(args) + list(kwargs.values())

        if any(
            isinstance(val, (int, float))
            and not isinstance(val, bool)
            and val <= 0
            for val in all_values
        ):
            print("Invalid input: Numbers must be positive.")
            return None

        return func(*args, **kwargs)

    return wrapper


@validate_positive
def calculate_area(length, width):
    return length * width


print(calculate_area(10, 5))
print(calculate_area(-10, 5))
print(calculate_area(10, 0))
