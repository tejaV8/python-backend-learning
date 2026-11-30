def logger(func):

    def wrapper(*args, **kwargs):
        print("Function execution started")

        # Execute the original function and store its result
        result = func(*args, **kwargs)

        print("Function execution completed")

        return result

    return wrapper

@logger
def addition(a, b):
    return a + b

print(addition(10, 20))
