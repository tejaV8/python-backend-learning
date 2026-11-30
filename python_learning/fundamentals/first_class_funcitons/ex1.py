def addition(a,b):
    return a+b

def subtraction(a,b):
    return a-b

def calculate(func, a,b):
    return func(a,b)

a = int(input("Enter first number: ").strip())
b = int(input("Enter second number: ").strip())


print(calculate(addition, a, b))
print(calculate(subtraction, a, b))
