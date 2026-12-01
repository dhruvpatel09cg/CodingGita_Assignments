# ===============================================================================================================

# Part C — Statement-Based Programming Questions

# ===============================================================================================================

# Section 1 — Parameters and Return Values

# Q31
# def calculate_bill(price, quantity):
#     total = price*quantity
#     return total

# price = int(input("Price:"))
# qun = int(input("Quantity:"))

# bill = calculate_bill(price,qun)
# print("Total Bill:",bill)

# Q32
# def convert_time(total_minutes):
#     hours = total_minutes//60
#     minutes = total_minutes%60
#     return hours,minutes

# hours, minutes = convert_time(135)
# print("Hours:",hours)
# print("Minutes:",minutes)

# Q33
# def calculate_marks(mark_1, mark_2, mark_3):
#     total = mark_1+mark_2+mark_3
#     avg = total/3
#     return total, avg

# total, average = calculate_marks(70, 80, 90)
# print("Total:",total)
# print("Average:",average)

# Q34
# def calculate_final_price(price, discount):
#     discount_amount = price*discount/100
#     final = price-discount_amount
#     return discount_amount, final

# discount, final = calculate_final_price(2500, 20)
# print("Discount Amount:",discount)
# print("Final Price:",final)

# ===============================================================================================================

# Section 2 — Default Arguments

# Q35
# def calculate_ticket_price(number_of_tickets, price_per_ticket=200):
#     final = number_of_tickets*price_per_ticket
#     return final

# res1 = calculate_ticket_price(4)
# print(res1)

# res2 = calculate_ticket_price(3, 250)
# print(res2)

# Q36
# def calculate_salary(basic_salary, bonus=1500, deduction=500):
#     final = basic_salary+bonus-deduction
#     return final

# res1 = calculate_salary(20000)
# print(res1)

# res2 = calculate_salary(25000, 3000)
# print(res2)

# res3 = calculate_salary(30000, 4000, 1000)
# print(res3)

# ===============================================================================================================

# Section 3 — Keyword Arguments and Combining Arguments

# Q37
# def display_profile(name, age, city, course):
#     print("---------- STUDENT PROFILE ----------")
#     print(f"Name   : {name}")
#     print(f"Age    : {age}")
#     print(f"City   : {city}")
#     print(f"Course : {course}")
#     print("-------------------------------------")

# display_profile(age=34, course="BCA", name="Neha", city="Surat")

# Q38
# def recharge_details(customer_name, amount, validity=28, data_per_day=1.5):
#     print("Name:",customer_name)
#     print("Recharge Amount:",amount)
#     print("Validity:",validity)
#     print("Daily Data Allowance:",data_per_day)

# recharge_details("Rohan", 299)
# recharge_details("Priya", 399, 56)
# recharge_details("Aman", 199, 28, data_per_day=2.0)
# recharge_details("Neha", 599, data_per_day=3.0, validity=20)

# Q39
# def create_order(item_name, quantity, price_per_item=100, delivery_charge=40):
#     cost = quantity*price_per_item
#     final = cost + delivery_charge
#     return cost, final

# cost, final = create_order("Pen", 5, delivery_charge=10)
# print("Item Cost:",cost)
# print("Final Amount:",final)

# Q40
# def calculate_course_fee(course_name, base_fee, discount=10, registration_charge=500):
#     discount_amount = base_fee*discount/100
#     after_discount = base_fee-discount_amount
#     final = after_discount+registration_charge
#     print(f"Course: {course_name}\nBase Fee: {base_fee}\nDiscount: {discount}\nRegistration Charge: {registration_charge}\nExpected Discount: {discount_amount}\nPayable Fees: {final}")

# calculate_course_fee("BBA", 20000, discount=5)