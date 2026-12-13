# Problems 3.1 - 3.4: Employee with public, protected and private members,
# getters (3.2), a setter (3.3) and a setter with validation (3.4)
class Employee:
    def __init__(self, name, age, salary):
        self.name = name          # public
        self._salary = salary     # protected
        self.__age = age          # private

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


# Problem 3.1: Public, and Private
e = Employee("Hana", 25, 25000)
print(e.name)
print(e._salary)
# print(e.__age)  # AttributeError: 'Employee' object has no attribute '__age' (private, name-mangled)

# Problem 3.2: Getters
print(e.get_name())
print(e.get_age())

# Problem 3.3: Setters
e.set_age(30)
print(e.get_age())

# Problem 3.4: A Setter with Validation
e.set_salary(30000)
print(e._salary)
e.set_salary(-500)
print(e._salary)


# Problem 3.5: Predict the Output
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


a = Account("Sara", 500)
a.set_balance(-20)
a.set_balance(750)
print(a.owner, a.get_balance())
# print(a.__balance)  # AttributeError: __balance is private
