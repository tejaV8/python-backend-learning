def logger(func):

    def wrapper():
        print("Function execution started")
        func()
        print("Function execution completed")

    return wrapper


def greet():
    print("Hello, welcome!")

greet = logger(greet)
greet()
