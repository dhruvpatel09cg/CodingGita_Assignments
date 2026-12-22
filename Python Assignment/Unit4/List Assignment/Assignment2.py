# Section A -- Output Guessing

# Topic 1: Membership Operator (in)

# Q1
# text = "python"
# print("p" in text) # True
# print("P" in text) # False
# print("tho" in text) # True
# print("java" in text) # False

# Q2
# numbers = [10, 20, 30, 40, 50]
# print(10 in numbers) # True
# print(25 in numbers) # False
# print(50 in numbers) # True
# print(10 not in numbers) # False

# Topic 2: Concatenation (+)

# Q3
# a = "Good"
# b = "Morning"
# print(a + b) # GoodMorning
# print(a + " " + b) # Good Morning

# Q4
# first = [1, 2]
# second = [3, 4]
# result = first + second
# print(result) # [1, 2, 3, 4]
# print(first) # [1, 2]
# print(second) # [3, 4]

# Topic 3: append() Method

# Q5
# numbers = []
# numbers.append(10)
# numbers.append(20)
# numbers.append(30)
# print(numbers) # [10, 20, 30]
# print(len(numbers)) # 3

# Q6
# details = []
# details.append("Aarav")
# details.append(18)
# details.append(True)
# details.append(75.5)
# print(details) # ["Aarav", 18, True, 75.5]
# print(type(details[1])) # <class 'int'>
# print(type(details[2])) # <class 'bool'>

# Topic 4: Assignment and Reference Behaviour

# Q7
# a = 10
# b = a
# b += 1
# print(a) # 10
# print(b) # 11

# Q8
# first = [1, 2, 3]
# second = first
# second += [4]
# print(first) # [1, 2, 3, 4]
# print(second) # [1, 2, 3, 4]
# print(first is second) # True

# Q9
# first = [5, 10, 15]
# second = first
# second.append(20)
# print(first) # [5, 10, 15, 20]
# print(second) # [5, 10, 15, 20]
# print(id(first) == id(second)) # True

# Q10
# first = [1, 2, 3]
# second = first.copy()
# second.append(4)
# print(first) # [1, 2, 3]
# print(second) # [1, 2, 3, 4]
# print(first is second) # False
# print(first == second) # False

# Q11
# first = ["red", "green", "blue"]
# second = first.copy()
# print(first == second) # True
# print(first is second) # False
# print(id(first) == id(second)) # False

# Topic 5: insert() Method

# Q12
# numbers = [10, 30, 40]
# numbers.insert(1, 20)
# numbers.insert(0, 5)
# print(numbers) # [5, 10, 20, 30, 40]

# Q13
# numbers = [0, 1]
# numbers.insert(5, 2)
# print(numbers) # [0, 1, 2]
# print(numbers[2]) # 2

# Topic 6: extend() Method

# Q14
# first = [1, 2]
# second = [3, 4]
# first.extend(second)
# print(first) # [1, 2, 3, 4]
# print(second) # [3, 4]

# Q15
# numbers = []
# numbers.extend([1, 2])
# numbers.extend([[3, 4]])
# print(numbers) # [1, 2, [3, 4]]
# print(len(numbers)) # 3
# print(numbers[2]) # [3, 4]

# Topic 7: pop() and remove() Methods

# Q16
# numbers = [10, 20, 30, 40]
# removed = numbers.pop()
# print(numbers) # [10, 20, 30]
# print(removed) # 40

# Q17
# numbers = [10, 20, 30, 40, 50]
# removed = numbers.pop(1)
# print(numbers) # [10, 30, 40, 50]
# print(removed) # 20

# Q18
# numbers = [1, 2, 2, 3, 2, 4]
# numbers.remove(2)
# print(numbers) # [1, 2, 3, 2, 4]
# print(numbers.count(2)) # 2

# Topic 8: del and clear()

# Q19
# numbers = [10, 20, 30, 40, 50]
# del numbers[1]
# print(numbers) # [10, 30, 40, 50]

# Q20
# numbers = [10, 20, 30, 40, 50, 60]
# del numbers[1:4]
# print(numbers) # [10, 50, 60]

# Q21
# numbers = [1, 2, 3, 4]
# numbers.clear()
# print(numbers) # []
# print(len(numbers)) # 0

# Topic 9: index() and count() Methods

# Q22
# numbers = [10, 20, 30, 20, 40]
# print(numbers.index(20)) # 1
# print(numbers.index(40)) # 4

# Q23
# numbers = [1, 2, 3, 3, 3, 4, 4, 5]
# print(numbers.count(3)) # 3
# print(numbers.count(4)) # 2
# print(numbers.count(7)) # 0

# Topic 10: sort() and reverse() Methods

# Q24
# numbers = [20, 10, 5, 10, 13, 34]
# numbers.sort()
# print(numbers) # [5, 10, 10, 13, 20, 34]
# words = ["ball", "apple", "cat"]
# words.sort()
# print(words) # ["apple", "ball", "cat"]

# Q25
# first = [5, 2, 8, 1]
# first.sort()
# print(first) # [1, 2, 5, 8]
# first.reverse()
# print(first) # [8, 5, 2, 1]
# second = [5, 2, 8, 1]
# second.reverse()
# print(second) # [1, 8, 2, 5]

# Section B -- Statement-Based Programming

# Topic 1: Membership Operator (in)

# Q26
# string = input("Enter a word: ")
# char = input("Enter a character: ")
# if char in string:
#     print(f"{char} is present in {string}")
# else:
#     print(f"{char} is not present in {string}")

# Q27
# numbers = [12, 25, 38, 45, 50, 63]
# num = int(input("Enter a number: "))
# if num in numbers:
#     print(num, "is present in the list.")
# else:
#     print(num, "is not present in the list.")

# Topic 2: Concatenation (+)

# Q28
# first = input("Enter first name: ")
# last = input("Enter last name: ")
# full_name = first + " " + last
# print("Full name:", full_name)

# Q29
# first = [10, 20, 30]
# second = [40, 50, 60]
# third = first + second
# print("First list:", first)
# print("Second list:", second)
# print("Combined list:", third)

# Topic 3: append() Method and User Input

# Q30
# n = int(input("How many numbers do you want to enter? "))
# numbers = []
# for i in range(n):
#     num = int(input(f"Enter {i+1}-number: "))
#     numbers.append(num)
# print("Final list:", numbers)
# print("Total elements:", len(numbers))

# Q31
# n = int(input("How many students? "))
# students = []
# for i in range(n):
#     name = input(f"Enter student {i+1} name: ")
#     students.append(name)
# print("Student names:", students)

# Q32
# n = int(input("How many numbers? "))
# numbers = []
# even = []
# for i in range(n):
#     num = int(input(f"Enter number {i+1}: "))
#     numbers.append(num)
#     if num % 2 == 0:
#         even.append(num)
# print("Original list:", numbers)
# print("Even numbers:", even)

# Topic 4: Reference Behaviour and Shallow Copy

# Q33
# first = [10, 20, 30]
# second = first
# second.append(40)
# print("First list:", first)
# print("Second list:", second)
# print("Same object:", first is second)

# Q34
# original = [2, 4, 6, 8]
# copied = original.copy()
# copied.append(10)
# print("Original list:", original)
# print("Copied list:", copied)
# print("Same object:", original is copied)
# print("Original ID:", id(original))
# print("Copied ID:", id(copied))

# Q35
# original = [[1, 2], [3, 4]]
# copied = original.copy()
# copied[0]+=[5]
# copied[1]=[7, 8]
# print(original)
# print(copied)

# Topic 5: insert() Method

# Q36
# numbers = [10, 20, 40, 50]
# num = int(input("Enter a number: "))
# index = int(input("Enter an index: "))
# numbers.insert(index, num)
# print("Updated list:", numbers)

# Q37
# names = ["Riya", "Aman", "Karan"]
# name = input("Enter a name: ")
# names.insert(0, name)
# print("Updated names:", names)

# Topic 6: extend() Method

# Q38
# morning_batch = ["Aarav", "Riya", "Kabir"]
# evening_batch = ["Meera", "Dev"]
# morning_batch.extend(evening_batch)
# print("Morning batch:", morning_batch)
# print("Evening batch:", evening_batch)

# Q39
# numbers = []
# numbers.extend([10, 20])
# numbers.extend([30, 40, 50])
# print("Final list:", numbers)
# print("Length:", len(numbers))

# Topic 7: pop() and remove() Methods

# Q40
# numbers = [10, 20, 30, 40, 50]
# removed = numbers.pop()
# print("Updated list:", numbers)
# print("Removed value:", removed)

# Q41
# numbers = [5, 10, 15, 20, 25, 30]
# index = int(input("Enter index to remove: "))
# removed = numbers.pop(index)
# print("Removed value:", removed)
# print("Updated list:", numbers)

# Q42
# numbers = [10, 20, 30, 20, 40, 20]
# num = int(input("Enter value to remove: "))
# if num in numbers:
#     numbers.remove(num)
# print("Updated list:", numbers)

# Topic 8: del and clear()

# Q43
# numbers = [10, 20, 30, 40, 50, 60, 70]
# del numbers[1]
# del numbers[2:4]
# print("Final list:", numbers)

# Q44
# subjects = ["Python", "Maths", "English", "Physics"]
# subjects.clear()
# print("Subjects:", subjects)
# print("Length:", len(subjects))

# Topic 9: index() and count() Methods

# Q45
# numbers = [12, 25, 18, 25, 30, 25]
# num = int(input("Enter number to search: "))
# index = numbers.index(num)
# print("First occurrence index:", index)

# Q46
# numbers = [2, 4, 2, 6, 2, 8, 4, 10]
# num = int(input("Enter number: "))
# total = numbers.count(num)
# print(num, "occurs", total, "times.")

# Topic 10: sort() and reverse() Methods

# Q47
# numbers = [45, 12, 78, 23, 9, 56]
# numbers.sort()
# print("Ascending order:", numbers)
# numbers.sort(reverse=True)
# print("Descending order:", numbers)

# Q48
# names = ["Rohan", "Aman", "Meera", "Karan", "Asha"]
# names.sort()
# print("Sorted names:", names)

# Q49
# numbers = [10, 30, 20, 50, 40]
# print("Before reverse:", numbers)
# numbers.reverse()
# print("After reverse:", numbers)

# Topic 11: Nested Lists and Nested Loops

# Q50
# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# print("First element:",matrix[0][0])
# matrix[0][0]=10
# print("Updated matrix:",matrix)
# for i in range(len(matrix)):
#     for j in matrix[i]:
#         print(j)