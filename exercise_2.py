# Problem 2.1: Writing a Method
class Person:
    def __init__(self, name):
        self.name = name

    def greet(self):
        print(f"Hello, my name is {self.name}")


person1 = Person("Tasneem")
person2 = Person("Mohamed")
person1.greet()
person2.greet()


# Problem 2.2: Methods with Parameters and Return Values
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def scale(self, factor):
        self.width *= factor
        self.height *= factor


rectangle = Rectangle(4, 3)
print(rectangle.area())
print(rectangle.perimeter())
rectangle.scale(2)
print(rectangle.area())


# Problem 2.3: Changing the State of an Object
class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds")
        else:
            self.balance -= amount


account = BankAccount(100)
account.deposit(50)
account.withdraw(30)
account.withdraw(500)
print(account.balance)


# Problem 2.4: Class Properties and Instance Properties
class Cat:
    kind = "Cat"

    def __init__(self, name):
        self.name = name


c1 = Cat("Tom")
c2 = Cat("Kitty")
Cat.kind = "Feline"
c1.name = "Max"
print(c1.name, c2.name, c1.kind, c2.kind)
