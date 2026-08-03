class StudentDatabase:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_students(self):
        print("Student Details")
        print("-" * 30)

        for student in self.students:
            student.display()
