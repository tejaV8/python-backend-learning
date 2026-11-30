# 1. Safely get valid numbers
while True:
  try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    break
  except ValueError:
    print("Invalid input! Please enter valid numbers.")

# 2. Safely get a valid operator and perform calculation
while True:
  try:
    op = input("Enter an operator (+, -, *, /): ").strip()

    if op == "+":
      print("Result:", num1 + num2)
    elif op == "-":
      print("Result:", num1 - num2)
    elif op == "*":
      print("Result:", num1 * num2)
    elif op == "/":
      print("Result:", num1 / num2)
    else:
      raise ValueError(f"Invalid operator '{op}'")

    break  # Exits the loop only if calculation succeeds

  except ZeroDivisionError:
    print("Error: Cannot divide by zero! Choose a different operator (+, -, *).")
  except ValueError as e:
    print(f"Error: {e}. Please try again.")
