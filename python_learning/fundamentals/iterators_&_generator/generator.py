def even_numbers(limit):
    current = 2

    while current <= limit:
        yield current
        current += 2


for num in even_numbers(10):
    print(num)
