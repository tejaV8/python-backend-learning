from operations import arithmetic as ar
from operations import advanced as adv


def get_number(prompt):
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def main():
    while True:
        print("\n========== CALCULATOR ==========")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Power")
        print("6. Square Root")
        print("7. Modulo")
        print("8. Exit")

        choice = input("\nEnter choice: ").strip()

        if choice == "8":
            print("Exiting calculator. Goodbye!")
            break

        if choice not in ("1", "2", "3", "4", "5", "6", "7"):
            print("Invalid choice. Please select 1-8.")
            continue

        try:
            if choice == "6":
                a = get_number("Enter a number: ")
                result = adv.sqrt(a)

            else:
                a = get_number("Enter first number: ")
                b = get_number("Enter second number: ")

                if choice == "1":
                    result = ar.add(a, b)

                elif choice == "2":
                    result = ar.sub(a, b)

                elif choice == "3":
                    result = ar.mul(a, b)

                elif choice == "4":
                    result = ar.div(a, b)

                elif choice == "5":
                    result = adv.power(a, b)

                elif choice == "7":
                    result = adv.modulo(a, b)

            print("Result:", result)

        except ZeroDivisionError:
            print("Error: Cannot divide by zero.")

        except ValueError as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
