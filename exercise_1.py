class Box:
    color = "brown"


class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id


class Laptop:
    def __init__(self):
        self.brand = "Dell"
        self.ram = 8


class Person:
    def __init__(self, name, age=18):
        self.name = name
        self.age = age


b1 = Box()
b2 = Box()
print(b1.color)
print(b2.color)
print(Box)

s1 = Student("Mona", 1001)
s2 = Student("Omar", 1002)
print(s1.name, s1.student_id)
print(s2.name, s2.student_id)

laptop = Laptop()
print(laptop.brand, laptop.ram)

p1 = Person("Mona")
p2 = Person("Omar", 25)
print(p1.name, p1.age)
print(p2.name, p2.age)

# Modifying and adding properties
person1 = Person("Hana", 20)
person2 = Person("Ali", 22)
person1.age = 21
print(person1.age)
person1.city = "Giza"
print(person1.city)

# print(person2.city)  # AttributeError: 'Person' object has no attribute 'city' (city was added to person1 only)
