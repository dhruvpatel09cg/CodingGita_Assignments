from student.student_utils import calculate_total
from student.student_utils import calculate_percentage
from student.student_utils import check_pass

name = input("Enter name:")
m1 = int(input("Marks in subject1:"))
m2 = int(input("Marks in subject2:"))
m3 = int(input("Marks in subject3:"))

print(name)

total = calculate_total(m1,m2,m3)
print(total)

print(calculate_percentage(total))
print(check_pass(m1,m2,m3))