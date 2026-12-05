class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited {amount:g}")
        else:
            print("Invalid amount")

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient funds")
        else:
            self.__balance -= amount
            print(f"Withdrew {amount:g}")

    def get_balance(self):
        return self.__balance

    def __str__(self):
        return f"Owner: {self.owner}, Balance: {self.__balance:g}"


owner = input("Enter the owner name: ").strip()
opening_balance = float(input("Enter the opening balance: "))
account = BankAccount(owner, opening_balance)

deposit_amount = float(input("Enter the deposit amount: "))
account.deposit(deposit_amount)

withdraw_amount = float(input("Enter the withdrawal amount: "))
account.withdraw(withdraw_amount)

print(account)
