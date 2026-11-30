import random
from functools import wraps


def retry(max_attempts):

    def decorator(func):

        @wraps(func)
        def wrapper(*args, **kwargs):

            for attempt in range(1, max_attempts + 1):

                try:
                    return func(*args, **kwargs)

                except Exception as e:
                    print(f"Attempt {attempt} failed: {e}")

                    if attempt == max_attempts:
                        raise

        return wrapper

    return decorator


@retry(max_attempts=3)
def fetch_data():
    if random.random() < 0.7:
        raise ConnectionError("Connection failed")

    return "Data fetched successfully!"


print(fetch_data())
