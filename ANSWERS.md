# Lab 6 - Written Answers

Answers to the questions that ask to explain, predict, or trace. All outputs below were checked by running the code.

## Exercise 1

### Problem 1.1 - Attributes and Behaviour

| Object  | Attributes (data)                  | Behaviours (actions)        |
|---------|------------------------------------|-----------------------------|
| Student | name, student_id, gpa              | attend_class(), take_exam() |
| Car     | brand, model, color                | start(), brake()            |
| Invoice | invoice_number, date, total_amount | add_item(), print_invoice() |

**Class vs object:** `Car` is the class (the blueprint that says every car has a brand, a model and a color), and `my_car = Car("Toyota", "Corolla", "red")` is an object (one real car built from that blueprint).

The same classes are written as runnable code at the top of `exercise_1.py`.

### Problem 1.2 - Creating a Class and Objects

`print(Box)` displays `<class '__main__.Box'>`. It prints the class itself (the blueprint), not an object, and `__main__` means the class was defined in the file being run.

### Problem 1.4 - Default Values

`p1 = Person("Mona")` uses the default value (`age = 18`) because no age was passed. `p2 = Person("Omar", 25)` passes 25, so the default is ignored.

### Problem 1.5 - Modifying and Adding Properties

`print(p2.city)` raises:

```text
AttributeError: 'Person' object has no attribute 'city'
```

`city` was added to `p1` only. Each object has its own attributes, so `p2` never got `city`.

## Exercise 2

### Problem 2.4 - Class vs Instance Properties

Output:

```text
Max Kitty Feline Feline
```

- `kind` is a **class property**: shared by all objects, so changing `Cat.kind` changes it for `c1` and `c2`.
- `name` is an **instance property**: each object has its own, so changing `c1.name` does not affect `c2`.

## Exercise 3

### Problem 3.1 - Public, Protected, Private

| Member    | Type      | How Python shows it      |
|-----------|-----------|--------------------------|
| `name`    | Public    | No underscore            |
| `_salary` | Protected | One underscore `_`       |
| `__age`   | Private   | Two underscores `__`     |

`print(e.name)` works and prints `Hana`. `print(e._salary)` works and prints `25000` (protected is only a convention). `print(e.__age)` fails with:

```text
AttributeError: 'Employee' object has no attribute '__age'
```

Python renames private members internally (name mangling to `_Employee__age`), so they cannot be reached by their normal name from outside the class.

### Problem 3.5 - Predict the Output

```text
Invalid amount
Sara 750
```

- `set_balance(-20)` is rejected, so it prints `Invalid amount`.
- `set_balance(750)` is accepted.
- Adding `print(a.__balance)` at the end raises `AttributeError`, because `__balance` is private.

## Exercise 4

### Problem 4.1 - Find the Errors: Defining a Class

1. `class Student` is missing the colon. It must be `class Student:`.
2. `__init__(name, grade)` is missing `self`. It must be `__init__(self, name, grade)`.
3. `name = name` creates local variables only. It must be `self.name = name` and `self.grade = grade`.

```python
class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def show(self):
        print(self.name, self.grade)


s = Student("Mona", 90)
s.show()
```

### Problem 4.2 - Find the Errors: Using Objects

1. `return brand + ...` must use `self.brand`, because `brand` is not defined inside the method.
2. `Car("Ford")` is missing the `year` argument.
3. `print(c1.describe)` prints the method object instead of calling it. It must be `c1.describe()`.
4. `print(c1.color)` fails because `Car` has no `color` attribute.

```python
class Car:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

    def describe(self):
        return self.brand + " " + str(self.year)


c1 = Car("Ford", 2026)
print(c1.describe())
```

### Problem 4.3 - Trace the Objects

| Step | Statement         | a.value | b.value |
|------|-------------------|---------|---------|
| 1    | `a = Counter()`   | 0       |         |
| 2    | `b = Counter(10)` | 0       | 10      |
| 3    | `a.add()`         | 1       | 10      |
| 4    | `a.add(5)`        | 6       | 10      |
| 5    | `b.add(2)`        | 6       | 12      |

Output:

```text
6 12
```

### Problem 4.4 - Predict the Output

The `Dog` class in the lab has no `__str__()` method, so `print(d1)` prints a memory address like:

```text
<__main__.Dog object at 0x000002110F77C8C0>
<__main__.Dog object at 0x000002110F77C8F0>
<__main__.Dog object at 0x000002110F77C8C0>
```

With a `__str__()` method that shows the name, age, and sound (see `DogWithStr` in `exercise_4.py`), the output is:

```text
Buddy is 3 and says Woof
Rex is 5 and says Woof
Buddy is 3 and says Bark
```

**Why the last line changes:** `sound` is a class property shared by every `Dog`. `Dog.sound = "Bark"` changes the shared value, so `d1` sees the new sound even though `d1` itself was not modified.
