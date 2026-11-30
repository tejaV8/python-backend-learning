def multiplication(n):

    def multiply(x):
        return x*n

    return multiply

double = multiplication(2)
triple = multiplication(3)

print(double(10))
print(triple(10))
