
class BankAccount:
    def __init__(self):
        while True:
            self.account_holder = input("Enter account holder name: ").strip()
            if self.account_holder:
                break
            print("Error: Name cannot be empty.")

        self.account_number = input("Enter account number: ").strip()

        while True:
            try:
                balance = float(input("Enter initial balance: "))
                if balance >= 0:
                    self.__balance = balance
                    break
                print("Error: Initial balance cannot be negative.")
            except ValueError:
                print("Error: Enter a valid amount.")

        print("\nAccount created successfully!")

    def deposit(self):
        try:
            amount = float(input("Enter deposit amount: "))

            if amount > 0:
                self.__balance += amount
                print("Deposit successful!")
            else:
                print("Error: Deposit amount must be greater than zero.")

        except ValueError:
            print("Error: Enter a valid amount.")

    def withdraw(self):
        try:
            amount = float(input("Enter withdrawal amount: "))

            if amount <= 0:
                print("Error: Withdrawal amount must be greater than zero.")
            elif amount > self.__balance:
                print("Transaction failed! Insufficient balance.")
            else:
                self.__balance -= amount
                print("Withdrawal successful!")

        except ValueError:
            print("Error: Enter a valid amount.")

    def check_balance(self):
        return self.__balance

    def display_details(self):
        print("\n========== ACCOUNT DETAILS ==========")
        print("Account Holder:", self.account_holder)
        print("Account Number:", self.account_number)
        print("Balance: ₹", self.__balance)


if __name__ == "__main__":
    acc1 = BankAccount()

    while True:
        print("\n========== BANK MENU ==========")
        print("1. Deposit Money")
        print("2. Withdraw Money")
        print("3. Check Balance")
        print("4. Display Account Details")
        print("5. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

            if choice == 1:
                acc1.deposit()

            elif choice == 2:
                acc1.withdraw()

            elif choice == 3:
                print("Current Balance: ₹", acc1.check_balance())

            elif choice == 4:
                acc1.display_details()

            elif choice == 5:
                print("Thank you for using our banking system!")
                break

            else:
                print("Invalid choice! Please select 1-5.")

        except ValueError:
            print("Invalid input! Please enter a number.")
