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


e = Employee("Hana", 25, 25000)
print(e.name)
print(e._salary)
# print(e.__age)  # AttributeError: 'Employee' object has no attribute '__age' (private, name-mangled)

print(e.get_name())
print(e.get_age())
e.set_age(30)
print(e.get_age())

e.set_salary(30000)
print(e._salary)
e.set_salary(-500)
print(e._salary)

a = Account("Sara", 500)
a.set_balance(-20)
a.set_balance(750)
print(a.owner, a.get_balance())
# print(a.__balance)  # AttributeError: __balance is private
