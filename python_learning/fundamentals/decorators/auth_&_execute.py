import time
from functools import wraps


def authenticate(func):

    @wraps(func)
    def wrapper(*args, **kwargs):
        if is_logged:
            return func(*args, **kwargs)

        print("Access Denied: Please login first.")

    return wrapper


def execution_timer(func):

    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()

        result = func(*args, **kwargs)

        end = time.perf_counter()

        execution_time = end - start

        print(f"Execution time: {execution_time:.6f} seconds")

        return result

    return wrapper


is_logged = False


@authenticate
@execution_timer
def dashboard():
    print("Welcome!")
    return "Dashboard loaded"


print(dashboard())
