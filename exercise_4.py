# Problem 4.3: Trace the Objects
class Counter:
    def __init__(self, start=0):
        self.value = start

    def add(self, n=1):
        self.value += n
        return self.value


a = Counter()
b = Counter(10)
a.add()
a.add(5)
b.add(2)
print(a.value, b.value)


# Problem 4.4: Predict the Output
class Dog:
    sound = "Woof"

    def __init__(self, name, age=1):
        self.name = name
        self.age = age

    def birthday(self):
        self.age += 1


d1 = Dog("Buddy")
d2 = Dog("Rex", 4)
d1.birthday()
d1.birthday()
d2.birthday()
print(d1)
print(d2)
Dog.sound = "Bark"
print(d1)


# Same Dog with __str__ so print() shows readable text and the class property change is visible
class DogWithStr:
    sound = "Woof"

    def __init__(self, name, age=1):
        self.name = name
        self.age = age

    def birthday(self):
        self.age += 1

    def __str__(self):
        return f"{self.name} is {self.age} and says {self.sound}"


d1 = DogWithStr("Buddy")
d2 = DogWithStr("Rex", 4)
d1.birthday()
d1.birthday()
d2.birthday()
print(d1)
print(d2)
DogWithStr.sound = "Bark"
print(d1)


# Problem 4.1 (corrected): colon after the class name, self in __init__, self.name / self.grade
class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def show(self):
        print(self.name, self.grade)


s = Student("Mona", 90)
s.show()


# Problem 4.2 (corrected): self.brand, pass the year, call describe(), no c1.color
class Car:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

    def describe(self):
        return self.brand + " " + str(self.year)


c1 = Car("Ford", 2026)
print(c1.describe())
