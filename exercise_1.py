# Problem 1.1: Attributes and Behaviour
# Each class has 3 attributes (data) and 2 behaviours (methods)
class Student:
    def __init__(self, name, student_id, gpa):
        self.name = name
        self.student_id = student_id
        self.gpa = gpa

    def attend_class(self):
        print(f"{self.name} is attending class.")

    def take_exam(self):
        print(f"{self.name} is taking an exam.")


class Car:
    def __init__(self, brand, model, color):
        self.brand = brand
        self.model = model
        self.color = color

    def start(self):
        print(f"The {self.color} {self.brand} {self.model} has started.")

    def brake(self):
        print(f"The {self.brand} {self.model} is braking.")


class Invoice:
    def __init__(self, invoice_number, date, total_amount):
        self.invoice_number = invoice_number
        self.date = date
        self.total_amount = total_amount

    def add_item(self, price):
        self.total_amount += price

    def print_invoice(self):
        print(f"Invoice {self.invoice_number} ({self.date}): {self.total_amount} EGP")


student = Student("Tasneem", 1001, 3.7)
student.attend_class()
student.take_exam()

my_car = Car("Toyota", "Corolla", "red")
my_car.start()
my_car.brake()

invoice = Invoice("INV-001", "2026-12-13", 100)
invoice.add_item(50)
invoice.print_invoice()

# Class vs object: Car is the class (the blueprint that says every car has a brand,
# a model and a color), and my_car is an object (one real car built from that blueprint).


# Problem 1.2: Creating a Class and Objects
class Box:
    color = "brown"


b1 = Box()
b2 = Box()
print(b1.color)
print(b2.color)
print(Box)


# Problem 1.3: The __init__() Constructor
class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id


s1 = Student("Tasneem", 1001)
s2 = Student("Mohamed", 1002)
print(s1.name, s1.student_id)
print(s2.name, s2.student_id)


# Problem 1.4: Default Constructor and Default Values
class Laptop:
    def __init__(self):
        self.brand = "Dell"
        self.ram = 8


laptop = Laptop()
print(laptop.brand, laptop.ram)


class Person:
    def __init__(self, name, age=18):
        self.name = name
        self.age = age


p1 = Person("Mona")
p2 = Person("Omar", 25)
print(p1.name, p1.age)
print(p2.name, p2.age)


# Problem 1.5: Modifying and Adding Properties (the lab's Person has no default age here)
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


p1 = Person("Hana", 20)
p2 = Person("Ali", 22)
p1.age = 21
print(p1.age)
p1.city = "Giza"
print(p1.city)

# print(p2.city)  # AttributeError: 'Person' object has no attribute 'city' (city was added to p1 only)
