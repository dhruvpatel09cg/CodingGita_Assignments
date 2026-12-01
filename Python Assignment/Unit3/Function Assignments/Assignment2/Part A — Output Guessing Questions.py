# ===============================================================================================================


# Part A — Output Guessing Questions

# ===============================================================================================================

# Section 1 — Parameters, Arguments, and Basic Return Values

# Q1
# def show_details(name, age):
#     print("Name:", name)
#     print("Age:", age)


# show_details("Riya", 19)
# # Name: Riya
# # Age: 19
# show_details("Aman", 20)
# # Name: Aman
# # Name: 20

# Q2
# def calculate_sum(a, b):
#     return a + b


# answer = calculate_sum(12, 8)
# print("Answer:", answer)
# # Answer: 20
# print(calculate_sum(5, 7))
# # 12

# Q3
# def multiply(a, b):
#     result = a * b
#     return result


# multiply(4, 5)
# print("Function completed")
# # Function completed

# Q4
# def square(number):
#     return number * number


# result = square(5)
# final_result = result + 10

# print(result)
# print(final_result)
# # 25
# # 35

# Q5
# def calculate(number):
#     return number + 5, number * 2


# first, second = calculate(10)

# print(first)
# print(second)
# print(first + second)
# # 15
# # 20
# # 35

# ===============================================================================================================

# Section 2 — Returning Values and Reusing Them

# Q6
# def get_price(price, quantity):
#     return price * quantity


# bill_1 = get_price(50, 3)
# bill_2 = get_price(20, 4)

# print("Bill 1:", bill_1)
# print("Bill 2:", bill_2)
# print("Total:", bill_1 + bill_2)
# # Bill 1: 150
# # Bill 2: 80
# # Total: 230

# Q7
# def add(a, b):
#     return a + b


# def double(number):
#     return number * 2


# answer = double(add(5, 3))
# print(answer)
# # 16

# Q8
# def rectangle(length, breadth):
#     area = length * breadth
#     perimeter = 2 * (length + breadth)
#     return area, perimeter


# a, p = rectangle(6, 4)

# print("Area:", a)
# print("Perimeter:", p)
# # Area: 24
# # Perimeter: 20

# Q9
# def get_discount(price):
#     return price * 10 / 100


# discount = get_discount(500)
# final_price = 500 - discount

# print("Discount:", discount)
# print("Final price:", final_price)
# print("Double discount:", discount * 2)
# # Discount: 50.0
# # Final price: 450.0
# # Double discount: 100.0

# Q10
# def first_function(number):
#     print(number * 2)


# def second_function(number):
#     return number * 2


# result_1 = first_function(6)
# # 12
# result_2 = second_function(6)

# print("First result:", result_1)
# print("Second result:", result_2)
# # First result: None
# # Second result: 12

# ===============================================================================================================

# Section 3 — Default Arguments

# Q11
# def greet(name, message="Welcome"):
#     print(message, name)


# greet("Rohan")
# # Welcome Rohan
# greet("Meera", "Good Morning")
# # Good Morning Meera

# Q12
# def calculate_bill(units, rate=5):
#     return units * rate


# print(calculate_bill(10))
# # 50
# print(calculate_bill(10, 8))
# # 80
# print(calculate_bill(5))
# # 25

# Q13
# def calculate_salary(basic, bonus=1000, deduction=500):
#     return basic + bonus - deduction


# print(calculate_salary(20000))
# # 20500
# print(calculate_salary(20000, 3000))
# # 22500
# print(calculate_salary(20000, 3000, 1000))
# # 22000

# Q14
# def calculate_total(price, quantity=2):
#     total = price * quantity
#     return total


# amount = calculate_total(150)
# print(amount)
# # 300

# amount = calculate_total(150, 4)
# print(amount)
# # 600

# Q15
# def make_message(name, course="Python", institute="ABC College"):
#     return name + " is learning " + course + " at " + institute


# print(make_message("Asha"))
# print(make_message("Kabir", "Java"))
# print(make_message("Neha", "C++", "XYZ Institute"))
# # Asha is learning Python at ABC College
# # Kabir is learning Java at ABC College
# # Neha is learning C++ at XYZ Institute

# ===============================================================================================================

# Section 4 — Keyword Arguments

# Q16
# def student(name, age, course):
#     print(name)
#     print(age)
#     print(course)


# student(age=18, course="B.Tech", name="Arjun")
# # Arjun
# # 18
# # B.Tech

# Q17
# def calculate(a, b, c):
#     return a + b * c


# print(calculate(c=4, a=2, b=3))
# print(calculate(b=5, c=2, a=10))
# # 14
# # 20

# Q18
# def calculate_amount(price, quantity, discount):
#     total = price * quantity
#     return total - discount


# amount = calculate_amount(discount=50, quantity=3, price=200)
# print("Payable amount:", amount)
# # Payable amount: 550

# ===============================================================================================================

# Section 5 — Combining Positional, Keyword, and Default Arguments

# Q19
# def order(item, quantity=1, price=100):
#     return quantity * price


# print(order("Pen"))
# # 100
# print(order("Notebook", 3))
# # 300
# print(order("Bag", 2, 500))
# # 1000

# Q20
# def introduce(name, age, city):
#     print(name, "is", age, "years old and lives in", city)


# introduce("Rahul", city="Ahmedabad", age=19)
# # Rahul is 19 years old and lives in Ahmedabad