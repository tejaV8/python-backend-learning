class MyContext:
    def __enter__(self):
        print("Starting...")
        return "Hello from context manager"

    def __exit__(self, exc_type, exc_value, traceback):
        print(exc_type)
        print(exc_value)
        return True

with MyContext() as obj:
    print(obj)
    raise ValueError("Test error")
