def my_decorator(func):

    def wrapper():
        print("Before function execution")
        func()
        print("After function execution")

    return wrapper


def greet():
    print("Hello!")


greet = my_decorator(greet)
greet()
