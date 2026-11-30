from functools import wraps

def limit_calls(max_calls):
    def decorator(func):
        calls = 0

        @wraps(func)
        def wrapper(*args, **kwargs):
            nonlocal calls

            if calls < max_calls:
                calls += 1
                return func(*args, **kwargs)
            else:
                print("Execution limit reached!")
        return wrapper
    return decorator

@limit_calls(3)
def greet():
    print("Hello!")

greet()
greet()
greet()
greet()
greet()
