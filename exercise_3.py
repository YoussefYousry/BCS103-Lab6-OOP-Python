class Employee:
    def __init__(self, name, age, salary):
        self.name = name
        self._salary = salary
        self.__age = age

    def get_name(self):
        return self.name

    def get_age(self):
        return self.__age

    def set_age(self, age):
        self.__age = age

    def set_salary(self, amount):
        if amount > 0:
            self._salary = amount
        else:
            print("Invalid salary")


class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def set_balance(self, amount):
        if amount >= 0:
            self.__balance = amount
        else:
            print("Invalid amount")


employee = Employee("Hana", 25, 25000)
print(employee.name)
print(employee._salary)
# print(employee.__age)  # AttributeError: __age is name-mangled

print(employee.get_name())
print(employee.get_age())
employee.set_age(30)
print(employee.get_age())

employee.set_salary(30000)
print(employee._salary)
employee.set_salary(-500)
print(employee._salary)

account = Account("Sara", 500)
account.set_balance(-20)
account.set_balance(750)
print(account.owner, account.get_balance())
