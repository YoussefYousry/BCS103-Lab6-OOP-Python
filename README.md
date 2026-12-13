# BCS103 Lab 6 - OOP Classes and Objects (Python)

Solutions for Lab 6: classes, objects, the `__init__()` constructor, `self`, methods, class vs instance properties, `__str__()`, access modifiers, getters, and setters.

---

## 1. Requirements

- Python **3.8 or newer**. No extra packages.

```bash
python --version
```

If Python is missing, install it from <https://www.python.org/downloads/> and **tick "Add python.exe to PATH"**. On Windows you can also use `py` instead of `python`.

---

## 2. Get the Code

```bash
git clone https://github.com/YoussefYousry/BCS103-Lab6-OOP-Python.git
cd BCS103-Lab6-OOP-Python
```

Or download a single file from GitHub with the **Download raw file** button.

---

## 3. Files

| File | Lab section | Needs input? |
|------|-------------|--------------|
| `exercise_1.py` | Exercise 1 - Attributes and behaviour (Student, Car, Invoice), classes, objects, `__init__`, default values, adding properties | No |
| `exercise_2.py` | Exercise 2 - Methods, `self`, return values, class vs instance properties | No |
| `exercise_3.py` | Exercise 3 - Public / protected / private, getters, setters | No |
| `exercise_4.py` | Exercise 4 - Tracing and corrected "find the errors" programs | No |
| `python_exercise_1.py` | Python Exercise 1 - Bank Account | Yes |
| `python_exercise_2.py` | Python Exercise 2 - Student Record | Yes |
| `python_exercise_3.py` | Python Exercise 3 - Library System | Yes |
| `ANSWERS.md` | Written answers: explain, predict the output, find the errors, trace tables | - |

**Study tip:** before running a file, predict its output on paper, then run it to check. That's how the lab questions are designed.

---

## 4. Exercises 1-4 (no input)

Run each file and compare with the expected output.

### `python exercise_1.py`

```text
Tasneem is attending class.
Tasneem is taking an exam.
The red Toyota Corolla has started.
The Toyota Corolla is braking.
Invoice INV-001 (2026-12-13): 150 EGP
brown
brown
<class '__main__.Box'>
Tasneem 1001
Mohamed 1002
Dell 8
Mona 18
Omar 25
21
Giza
```

### `python exercise_2.py`

```text
Hello, my name is Tasneem
Hello, my name is Mohamed
12
14
48
Insufficient funds
120
Max Kitty Feline Feline
```

### `python exercise_3.py`

```text
Hana
25000
Hana
25
30
30000
Invalid salary
30000
Invalid amount
Sara 750
```

### `python exercise_4.py`

```text
6 12
<__main__.Dog object at 0x...>
<__main__.Dog object at 0x...>
<__main__.Dog object at 0x...>
Buddy is 3 and says Woof
Rex is 5 and says Woof
Buddy is 3 and says Bark
Mona 90
Ford 2026
```

The `0x...` memory addresses differ on every run. The lab's `Dog` class has no `__str__()`, so `print(d1)` shows the address. `DogWithStr` adds `__str__()` to show the intended answer (see `ANSWERS.md`, Problem 4.4).

---

## 5. Python Exercises (with input)

Type the values shown after each prompt and press **Enter**.

### Python Exercise 1 - Bank Account

```bash
python python_exercise_1.py
```

**Test 1 - normal deposit and withdrawal**

```text
Enter the owner name: Sara
Enter the opening balance: 500
Enter the deposit amount: 100
Deposited 100
Enter the withdrawal amount: 30
Withdrew 30
Owner: Sara, Balance: 570
```

**Test 2 - invalid deposit and too-large withdrawal**

```text
Enter the owner name: Omar
Enter the opening balance: 100
Enter the deposit amount: -5
Invalid amount
Enter the withdrawal amount: 200
Insufficient funds
Owner: Omar, Balance: 100
```

### Python Exercise 2 - Student Record

```bash
python python_exercise_2.py
```

**Test 1 - grade B**

```text
Enter the student name: Mona
Enter the student ID: 1001
Enter mark 1: 80
Enter mark 2: 90
Enter mark 3: 70
Mona (ID: 1001) - Benha National University
Average: 80.0
Grade: B
```

**Test 2 - grade F**

```text
Enter the student name: Omar
Enter the student ID: 1002
Enter mark 1: 40
Enter mark 2: 55
Enter mark 3: 45
Omar (ID: 1002) - Benha National University
Average: 46.7
Grade: F
```

| Average | Grade |
|---------|-------|
| 85 or more | A |
| 70 - 84.9 | B |
| 50 - 69.9 | C |
| below 50 | F |

### Python Exercise 3 - Library System

```bash
python python_exercise_3.py
```

The library starts with 3 books: `Python Basics` (Ahmed), `Networks 101` (Laila), `Data Structures` (Omar). Titles are case-sensitive.

```text
Enter a title to borrow (done to stop): Python Basics
Borrowed: Python Basics
Enter a title to borrow (done to stop): Python Basics
Not available: Python Basics
Enter a title to borrow (done to stop): Algebra
Book not found: Algebra
Enter a title to borrow (done to stop): done
Python Basics by Ahmed - Borrowed
Networks 101 by Laila - Available
Data Structures by Omar - Available
```

All three Python Exercises produce **exactly** the sample output from the lab sheet.

---

## 6. Troubleshooting

| Problem | Fix |
|---------|-----|
| `'python' is not recognized` | Use `py file_name.py`, or reinstall Python with "Add to PATH" ticked. |
| `can't open file` | The terminal is in the wrong folder. `cd` into the folder with the files. |
| `ValueError: could not convert string to float` | A number was expected (e.g. balance, mark). Type digits only. |
