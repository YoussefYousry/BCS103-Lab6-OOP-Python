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
