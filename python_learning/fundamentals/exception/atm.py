class InsufficientFundsError(Exception):
    """Custom exception raised when withdrawal exceeds current balance."""

    pass


def atm():
    balance = 5000.00  # Starting balance in ₹

    while True:
        print("\n--- ATM Menu ---")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        try:
            choice = input("Choose an option (1-4): ").strip()

            if choice == "1":
                print(f"Current Balance: ₹{balance:.2f}")

            elif choice == "2":
                amount = float(input("Enter deposit amount: "))
                if amount <= 0:
                    raise ValueError("Deposit amount must be greater than zero.")
                balance += amount
                print(f"Deposited ₹{amount:.2f}. New Balance: ₹{balance:.2f}")

            elif choice == "3":
                amount = float(input("Enter withdrawal amount: "))
                if amount <= 0:
                    raise ValueError("Withdrawal amount must be greater than zero.")
                if amount > balance:
                    raise InsufficientFundsError(
                        f"Insufficient funds! Available balance: ₹{balance:.2f}"
                    )
                balance -= amount
                print(f"Withdrew ₹{amount:.2f}. Remaining Balance: ₹{balance:.2f}")

            elif choice == "4":
                print("Thank you for using the ATM. Goodbye!")
                break

            else:
                raise ValueError("Invalid menu option. Please enter 1, 2, 3, or 4.")

        except ValueError as e:
            # Handles both non-numeric input from float() and negative/zero amounts
            print(f"Input Error: {e}")

        except InsufficientFundsError as e:
            # Handles withdrawals larger than the current balance
            print(f"Transaction Failed: {e}")

        finally:
            print("-" * 25)


# Run the ATM program
atm()
