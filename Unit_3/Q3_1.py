# Name: Ayush Singh
# ERP / Roll No: 10356
# Section: J
# Unit: 3
# Question: 3.1

import math

class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, account_number, name, balance=0):
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must contain exactly 10 digits.")
        if not math.isfinite(balance) or balance < 0:
            raise ValueError("Invalid opening balance.")
        self._account_number = account_number
        self.name = name
        self.__balance = balance
        self.history = [f"Opening balance: {balance:.2f}"]
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(number):
        return len(number) == 10 and number.isascii() and number.isdigit()

    @classmethod
    def update_interest_rate(cls, rate):
        if not math.isfinite(rate) or rate < 0:
            raise ValueError("Invalid interest rate.")
        cls.interest_rate = rate

    def deposit(self, amount):
        if not math.isfinite(amount) or amount <= 0:
            raise ValueError("Invalid amount.")
        self.__balance += amount
        self.history.append(f"Deposit: {amount:.2f}")

    def withdraw(self, amount):
        if not math.isfinite(amount) or amount <= 0:
            raise ValueError("Invalid amount.")
        if amount > self.__balance:
            raise ValueError("Insufficient balance.")
        self.__balance -= amount
        self.history.append(f"Withdrawal: {amount:.2f}")

    def transfer(self, other, amount):
        if self is other:
            raise ValueError("Cannot transfer to the same account.")
        self.withdraw(amount)
        other.deposit(amount)
        self.history.append(f"Transferred {amount:.2f} to {other._account_number}")
        other.history.append(f"Received {amount:.2f} from {self._account_number}")

    def display(self):
        print("Account:", self._account_number, "| Name:", self.name)
        print(f"Balance: {self.__balance:.2f}")
        print("Transaction history:")
        for entry in self.history:
            print(entry)

accounts = {}

while True:
    print("\n1. Create account\n2. Deposit\n3. Withdraw\n4. Transfer\n5. Show account\n6. Update interest rate\n7. Bank details\n8. Exit")
    choice = input("Choice: ")
    try:
        if choice == "1":
            number = input("Account number: ")
            if number in accounts:
                raise ValueError("Account already exists.")
            name = input("Name: ")
            accounts[number] = BankAccount(number, name, float(input("Opening balance: ")))
            print("Account created.")
        elif choice in ("2", "3", "4", "5"):
            number = input("Account number: ")
            account = accounts[number]
            if choice == "2":
                account.deposit(float(input("Amount: ")))
            elif choice == "3":
                account.withdraw(float(input("Amount: ")))
            elif choice == "4":
                other = accounts[input("Receiver account number: ")]
                account.transfer(other, float(input("Amount: ")))
            else:
                account.display()
            if choice != "5":
                print("Transaction successful.")
        elif choice == "6":
            BankAccount.update_interest_rate(float(input("New rate: ")))
            print("Interest rate updated.")
        elif choice == "7":
            print("Total accounts:", BankAccount.total_accounts)
            print("Interest rate:", BankAccount.interest_rate, "%")
        elif choice == "8":
            break
        else:
            print("Invalid choice.")
    except KeyError:
        print("Account not found.")
    except ValueError as error:
        print("Error:", error)
