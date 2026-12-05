class Student:
    university = "Benha National University"

    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.marks = []

    def add_mark(self, mark):
        self.marks.append(mark)

    def average(self):
        if not self.marks:
            return 0
        return sum(self.marks) / len(self.marks)

    def grade(self):
        average = self.average()
        if average >= 85:
            return "A"
        if average >= 70:
            return "B"
        if average >= 50:
            return "C"
        return "F"

    def __str__(self):
        return f"{self.name} (ID: {self.student_id}) - {Student.university}"


name = input("Enter the student name: ").strip()
student_id = input("Enter the student ID: ").strip()
student = Student(name, student_id)

for i in range(1, 4):
    mark = float(input(f"Enter mark {i}: "))
    student.add_mark(mark)

print(student)
print(f"Average: {student.average():.1f}")
print(f"Grade: {student.grade()}")
