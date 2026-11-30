def power(base, raised):
    return base ** raised


def sqrt(n):
    if n < 0:
        raise ValueError("Cannot calculate square root of a negative number.")
    return n ** 0.5


def modulo(a, b):
    return a % b
