from student import Student
from database import StudentDatabase

db = StudentDatabase()

student1 = Student(1, "Ravi", 85)
student2 = Student(2, "Anita", 92)

db.add_student(student1)
db.add_student(student2)

db.display_students()
