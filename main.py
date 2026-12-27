from student import register_student
from course import create_course
from payment import process_payment

student = register_student(101, "Abigna")
course = create_course(201, "Python", 1500)


print("Course Management System - Student and Administration Portal")
print("Student:", student["name"])
print("Course:", course["title"])
print("Course Fee:", course["fee"])
print(process_payment(course["fee"]))