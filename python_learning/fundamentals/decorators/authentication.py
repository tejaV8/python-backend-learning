from functools import wraps

def authenticate(func):

    @wraps(func)

    def wrapper(*args, **kwargs):
        if is_logged:
            return func(*args, **kwargs)
        else:
            print("Access Denied: Please login first.")

    return wrapper

is_logged = True

@authenticate  # it is equal to authenticate(dashboard)
def dashboard():
    print("Welcome to your dashboard!")

dashboard()
