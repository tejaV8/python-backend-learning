import time

from functools import wraps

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

@execution_timer
def calculate():
    total = sum(range(1000000))
    return total

print(calculate())
