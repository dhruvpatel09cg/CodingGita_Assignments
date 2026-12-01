# ===============================================================================================================

# Part B — Find and Correct the Mistakes

# ===============================================================================================================

# Q21
# def calculate_sum(a, b):
#     return a + b

# num_1 = int(input("Enter first number: ")) # input was in string
# num_2 = int(input("Enter second number: ")) # input was in string

# result = calculate_sum(num_1, num_2)
# print("Sum:", result)

# Q22
# def calculate_total(price, quantity):
#     return price * quantity

# total = calculate_total(50,4) # quantity was missing
# print("Total:", total)

# Q23
# def calculate_square(number):
#     return(number * number) # used return instead of print

# result = calculate_square(6)
# print("Square:", result)

# Q24
# def calculate_price(price, quantity=1): # default argument was written before positional argument
#     return price * quantity

# print(calculate_price(100))
# print(calculate_price(100, 3))

# Q25
# def calculate_total(price, quantity):
#     return price * quantity

# result = calculate_total(price=80, quantity=5) # qty
# print("Total:", result)

# Q26
# def display_student(name, age, course):
#     print("Name:", name)
#     print("Age:", age)
#     print("Course:", course)

# display_student("Riya", 19, course="B.Tech") # removed one keyword argument

# Q27
# def calculate_bill(amount, tax=5):
#     tax_amount = amount * tax / 100
#     return tax_amount+amount # tax was added instead of tax_amount

# print("Bill:", calculate_bill(1000))

# Q28
# def calculate_final_price(price, discount):
#     discount_amount = price * discount / 100
#     return price - discount_amount

# price = 1000
# discount = 10

# result = calculate_final_price(price, discount)
# print("Final price:", result)

# Q29
# def calculate_delivery(amount, delivery_charge=40):
#     return amount + delivery_charge

# total = calculate_delivery(500, delivery_charge=60)
# print("Final amount:", total)

# Q30
# def calculate_marks(mark_1, mark_2, mark_3):
#     total = mark_1 + mark_2 + mark_3
#     average = total / 3
#     return total, average

# total, average= calculate_marks(70, 80, 90)

# print("Total:", total)
# print("Average:", average)