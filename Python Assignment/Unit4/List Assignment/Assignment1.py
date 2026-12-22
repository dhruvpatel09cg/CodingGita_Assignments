# Section A: List Basics and Indexing

# Q1
# student_details = ["Aarav", 18, "B.Tech", 1]
# print("Student details:",student_details)
# print("Data type:",type(student_details))
# print("Number of elements:",len(student_details))

# Q2
# languages = ["Python", "Java", "C", "C++", "JavaScript", "PHP"]
# print("First element:",languages[0])
# print("Third element:",languages[2])
# print("Last element:",languages[-1])
# print("Second-last element:",languages[-2])
# print("Element at index -4:",languages[-4])

# Q3
# cities = ["Delhi", "Mumbai", "Pune", "Jaipur", "Surat", "Kolkata"]
# cities[1]="Ahmedabad"
# cities[-1]="Chennai"
# print("Updated cities:",cities)
# text = "Python"
# print("Original string:",text)

# Q4
# numbers = [10, 20, 30, 40, 50, 60, 70, 80]
# print("First four:", numbers[:4])
# print("Index 2 to 5:", numbers[2:6])
# print("Last three:", numbers[-3:])
# print("Alternate elements:", numbers[::2])
# print("Reverse:", numbers[::-1])

# Section B: Loops and List Processing

# Q5
# numbers = [8, 12, 16, 20, 24]
# print("Using for loop:")
# for i in range(len(numbers)):
#     print(f"Index {i}: {numbers[i]}")
# print("Using while loop:")
# j=0
# while j<len(numbers):
#     print(f"Index {j}: {numbers[j]}")
#     j+=1

# Q6
# marks = [78, 85, 92, 66, 89]
# total = 0
# for i in marks:
#     total+=i
# print("Total marks:",total)
# print("Average marks:",total/len(marks))

# Q7
# digits = [1, 2, 3, 4, 5, 6]
# result = ""
# for i in range(len(digits)-1, -1, -1):
#     result += str(digits[i])
# print("Reverse number:", result)

# Q8
# numbers = [1, 2, 3, 4, 5, 6, 7, 8]
# # numbers = [10, 15, 21, 24, 30]
# result = ""
# for i in range(len(numbers)-1, -1, -1):
#     if numbers[i] % 2 == 0:
#         result += str(numbers[i])
# print("Even numbers in reverse order:", result)

# Q9
# numbers = [10, -4, 0, 8, -2, 0, 5]
# numbers = [-1, -2, -3, -4, -5]
# positive = 0
# negative = 0
# zero = 0
# for num in numbers:
#     if num > 0:
#         positive += 1
#     elif num < 0:
#         negative += 1
#     else:
#         zero += 1
# print("Positive numbers:", positive)
# print("Negative numbers:", negative)
# print("Zeros:", zero)

# Section C: Previous Concepts + Lists

# Q10
# numbers = [3, 8, 1, 6, 9, 4]
# odds = []
# evens = []
# for i in numbers:
#     if i%2==0:
#         evens+=[i]
#     else:
#         odds+=[i]
# print("Odd list:",odds)
# print("Even list:",evens)

# Q11
# numbers = [14, 5, 29, -3, 18, 10]
# largest = 0
# smallest = 1000
# for i in numbers:
#     if i<smallest:
#         smallest=i
#     if i>largest:
#         largest=i
# print("Largest:",largest)
# print("Smallest:",smallest)

# Q12
# first = [1, 2, 3, 2, 1]
# second = [1, 2, 2, 3]
# if first == first[::-1]:
#     print("First list is a palindrome: True")
# else:
#     print("First list is a palindrome: False")
# if second == second[::-1]:
#     print("Second list is a palindrome: True")
# else:
#     print("Second list is a palindrome: False")

# Q13
# first = [10, 20, 30, 40]
# second = [10, 20, 30, 40]
# third = [10, 20, 40, 30]
# print("first == second:", first == second)
# print("first == third:", first == third)
# print("second == third:", second == third)

# Q14
# first = []
# second = []
# third = first
# print("first == second:", first == second)
# print("first is second:", first is second)
# print("first == third:", first == third)
# print("first is third:", first is third)

# Q15
# numbers = [2, 4, 2, 5, 4, 6, 5, 7]
# new = []
# for i in numbers:
#     if i in new:
#         continue
#     else:
#         new+=[i]
# print("Original list:",numbers)
# print("List without duplicates:",new)