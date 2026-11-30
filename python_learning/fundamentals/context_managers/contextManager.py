from contextlib import contextmanager

@contextmanager
def database_connection():
    print("Connecting to database...")
    try:
        yield "Database Connection"
    finally:
        print("Closing database connection...")

with database_connection() as db:
    print(db)
