from student_utils import display,marks,result

name = input("Enter your name:")

m1 = int(input("Marks in subject1:"))
m2 = int(input("Marks in subject2:"))
m3 = int(input("Marks in subject3:"))

total = marks.calculate_total(m1,m2,m3)

percentage = marks.calculate_percentage(total)

res = result.check_pass(m1,m2,m3)

grade = result.calculate_grade(percentage)

print(display.display_report(name,total,percentage,res,grade))