# Q19
# def greet_students(name):
#     student_name = name
#     print(f"Welcome to Python, {student_name}!")

# greet_students("Travis")
# greet_students("Yash")

# Q20
# def addition(a,b):
#     res = a+b
#     print(res)

# def subtraction(a,b):
#     res = a-b
#     print(res)

# def multiply(a,b):
#     res = a*b
#     print(res)

# def divide(a,b):
#     res = a/b
#     print(res)

# addition(10,2)
# subtraction(10,2)
# multiply(10,2)
# divide(10,2)

# Q21
# def display_result(name,marks1,marks2,marks3):
#     total = marks1+marks2+marks3
#     avg = total/3
#     print(f"{name} got total marks {total} making {avg:.2f}%")

# display_result("Usain",43,78,86)
# display_result("Ish",85,97,48)
# display_result("Om",95,23,95)

# Q22
# visitor_count = 0
# def record_visit():
#     global visitor_count
#     visitor_count+=1
#     print("Visitors:",visitor_count)

# record_visit()
# record_visit()
# record_visit()
# record_visit()
# record_visit()
# print("Final count:",visitor_count)

# Q23
# total_amount = 0
# def add_item(price):
#     global total_amount
#     total_amount+=price
#     print("Current amount:",total_amount)

# add_item(450)
# add_item(80)
# add_item(270)
# add_item(40)
# add_item(120)

# print("Final price:",total_amount)

# Q24
# def celsius_to_fahrenheit(temp):
#     fahrenheit = (temp*(9/5))+32
#     print("Fahrenheit:",fahrenheit)

# def fahrenheit_to_celsius(temp):
#     celsius = (temp-32)*(5/9)
#     print("Celsius:",round(celsius,2))

# celsius_to_fahrenheit(32)
# celsius_to_fahrenheit(0)
# celsius_to_fahrenheit(90)
# celsius_to_fahrenheit(100)

# fahrenheit_to_celsius(32)
# fahrenheit_to_celsius(0)
# fahrenheit_to_celsius(90)
# fahrenheit_to_celsius(100)

# Q25
# def find_largest(a, b, c):
#     if a>b and a>c:
#         largest = a
#     elif b>a and b>c:
#         largest = b
#     else:
#         largest = c
#     print("Largest no.:",largest)

# find_largest(34,25,86)
# find_largest(83,82,43)
# find_largest(34,95,25)

# Q26
# def calculate_salary(base_salary):
#     hra_amount = base_salary/5
#     ta_amount = base_salary/10
#     gross_salary = base_salary+hra_amount+ta_amount
#     print(f"Base salary: {base_salary}\nHRA amount: {hra_amount}\nTA amount: {ta_amount}\nGross salary: {gross_salary}")

# calculate_salary(45000)
# calculate_salary(300000)
# calculate_salary(20000)

# Q27
# attempt_count = 0
# def record_attempt():
#     global attempt_count
#     attempt_count+=1
#     print("Current attempt:",attempt_count)

# record_attempt()
# record_attempt()
# record_attempt()
# record_attempt()
# print("Final attempt:",attempt_count)

# Q28
# def login_system(user,password):
#     correct_user = "abc456"
#     correct_pass = "#abc@456"
#     def check_credentials():
#         if user==correct_user and password==correct_pass:
#             print("Login successful")
#         else:
#             print("Invalid username or password")
#     check_credentials()

# login_system("jdj","jry468")
# login_system("abc456","#abc@456")
# login_system("abc456","heu85")

# Q29
# def bank_account():
#     initial_bal = 600000
#     def show_balance():
#         print("Current balance:",initial_bal)
#     show_balance()

#     deposit = 200000
#     initial_bal+=deposit

#     show_balance()

# bank_account()

# Q30
# def bank_account():
#     bal = 5000
#     def deposit(amount):
#         nonlocal bal
#         bal += amount
#         print("Current Balance:",bal)

#     def withdraw(amount):
#         nonlocal bal
#         if bal>amount:
#             bal-=amount
#             print("Current Balance:",bal)
#         else:
#             print("Insufficient amount")

#     deposit(1000)
#     withdraw(2000)
#     deposit(500)
#     withdraw(6000)
#     withdraw(1000)

# bank_account()

# Q31
# def analyze_student(name,m1,m2,m3):
#     def calculate_total():
#         total = m1+m2+m3
#         return total
#     def calculate_average():
#         avg = (m1+m2+m3)/3
#         return round(avg,2)
#     def display_report():
#         print("Name:",name,
#               "\nTotal:",calculate_total(),
#               "\nAverage:",calculate_average())
#     display_report()

# analyze_student("Dhruv", 99,100,98)
# analyze_student("Peter",85,96,95)

# Q32
# def digital_wallet():
#     bal = 10000
#     def add_money(amount):
#         nonlocal bal
#         bal+=amount

#     def spend_money(amount):
#         nonlocal bal
#         if amount>bal:
#             print("Insufficient Balance")
#         else:
#             bal-=amount

#     def show_balance():
#         print("Current Balance:",bal)

#     add_money(1000)
#     show_balance()
#     spend_money(29000)
#     show_balance()
#     spend_money(5000)
#     show_balance()
#     add_money(10000)
#     show_balance()

# digital_wallet()

# Q33
# def electricity_bill(name,units):
#     def calculate_charge():
#         if units<=100:
#             bill = units*2
#         elif units<=200:
#             bill = units*3
#         else:
#             bill = units*5
#         return bill
    
#     def calculate_surcharge():
#         sur = calculate_charge()/20
#         return sur

#     def display_bill():
#         print(f"Name: {name}\nUnits: {units}\nElectricity charge: {calculate_charge()}\nSurcharge: {calculate_surcharge()}\nFinal bill: {calculate_surcharge()+calculate_charge()}")

#     display_bill()

# electricity_bill("Hardik",85)
# electricity_bill("Fenil",180)
# electricity_bill("Green",202)

# Q34
# def place_order(name,p1,p2,p3):
#     def calculate_subtotal():
#         total = p1+p2+p3
#         return total

#     def apply_discount():
#         if calculate_subtotal()>1000:
#             dis = calculate_subtotal()/10
#             return dis
#         return 0

#     def print_invoice():
#         print(f"Name: {name}\nSubtotal: {calculate_subtotal()}\nDiscount: {apply_discount()}\nFinal amount: {calculate_subtotal()-apply_discount()}")

#     print_invoice()

# place_order("Dhruv",300,4000,849)
# place_order("Megh",8500,849,835)
# place_order("Megha",80,56,93)

# Q35
# def attendance_tracker(name, total_classes, attended_classes):

#     def mark_attendance():
#         nonlocal attended_classes
#         attended_classes += 1

    # def calculate_percentage():
    #     percentage = (attended_classes / total_classes) * 100
    #     return percentage

    # def display_status():
    #     percentage = calculate_percentage()

    #     print("\nStudent Name:", name)
    #     print("Attended Classes:", attended_classes)
    #     print("Total Classes:", total_classes)
    #     print("Attendance Percentage:", round(percentage, 2), "%")

    #     if percentage >= 75:
    #         print("Eligibility Status: Eligible")
#         else:
#             print("Eligibility Status: Not Eligible")

#     display_status()

#     mark_attendance()
#     mark_attendance()
#     mark_attendance()

#     display_status()


# attendance_tracker("Dhruv", 40, 28)
# attendance_tracker("Rahul", 40, 25)