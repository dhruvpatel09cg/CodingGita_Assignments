# Q1
# n = int(input("How many no. you wanna add to list: "))
# nums = []
# for i in range(n):
#     num = int(input("Enter number:"))
#     nums.append(num)
# print("First:",nums[0])
# print("Last:",nums[-1])

# Q2
# n = int(input("How many colors you wanna add to list: "))
# colors = []
# for i in range(n):
#     color = input("Enter color:")
#     colors.append(color)
# tar = int(input("Targeted index:"))
# print(colors[tar])

# Q3
# n = int(input("How many food items you wanna add to list: "))
# foods = []
# for i in range(n):
#     food = input("Enter food: ")
#     foods.append(food)
# print(foods[-2])

# Q4
# n = int(input("How many scores you wanna add to list: "))
# scores = []
# for i in range(n):
#     score = int(input("Enter score: "))
#     scores.append(score)
# pos = int(input("Enter position: "))
# new_score = int(input("Enter new score: "))
# scores[pos] = new_score
# print(scores)

# Q5
# n = int(input("How many numbers you wanna add to list: "))
# numbers = []
# for i in range(n):
#     num = int(input("Enter number: "))
#     numbers.append(num)
# print(numbers[:3])

# Q6
# n = int(input("How many letters you wanna add to list: "))
# letters = []
# for i in range(n):
#     letter = input("Enter letter: ")
#     letters.append(letter)
# print(letters[2:])

# Q7
# n = int(input("How many numbers you wanna add to list: "))
# numbers = []
# for i in range(n):
#     num = int(input("Enter number: "))
#     numbers.append(num)
# print(numbers[::2])

# Q8
# n = int(input("How many letters you wanna add to list: "))
# letters = []
# for i in range(n):
#     letter = input("Enter letter: ")
#     letters.append(letter)
# print(letters[::-1])

# Q9
# n = int(input("How many numbers you wanna add to list: "))
# numbers = []
# for i in range(n):
#     num = int(input("Enter number: "))
#     numbers.append(num)
# new_num = int(input("Enter new number: "))
# numbers.append(new_num)
# print(numbers)

# Q10
# n = int(input("How many no. you wanna add to list: "))
# numbers = []
# for i in range(n):
#     num = int(input("Enter number: "))
#     numbers.append(num)
# m = int(input("How many no. you wanna add to new list: "))
# new = []
# for j in range(m):
#     num = int(input("Enter number: "))
#     new.append(num)
# numbers.extend(new)
# print(numbers)

# Q11
# n = int(input("How many numbers you wanna add to list: "))
# numbers = []
# for i in range(n):
#     num = int(input("Enter number: "))
#     numbers.append(num)
# target = int(input("Enter target number: "))
# print(numbers.count(target))

# Q12
# n = int(input("How many numbers you wanna add to list: "))
# numbers = []
# for i in range(n):
#     num = int(input("Enter number: "))
#     numbers.append(num)
# numbers.sort()
# print(numbers)

# Q13
# rows = int(input("Enter number of rows: "))
# cols = int(input("Enter number of columns: "))
# matrix = []
# for i in range(rows):
#     row = []
#     for j in range(cols):
#         num = int(input("Enter number: "))
#         row.append(num)
#     matrix.append(row)
# print(matrix[1][0])

# Q14
# rows = int(input("Enter number of rows: "))
# cols = int(input("Enter number of columns: "))
# matrix = []
# totals = []
# for i in range(rows):
#     row = []
#     row_sum = 0
#     for j in range(cols):
#         num = int(input("Enter number: "))
#         row.append(num)
#         row_sum+=num
#     matrix.append(row)
#     totals.append(row_sum)
# for k in totals:
#     print(k)

# Q15
# matrix1 = []
# matrix2 = []
# result = []
# for i in range(2):
#     row = []
#     for j in range(2):
#         num = int(input("Enter number: "))
#         row.append(num)
#     matrix1.append(row)

# for i in range(2):
#     row = []
#     for j in range(2):
#         num = int(input("Enter number: "))
#         row.append(num)
#     matrix2.append(row)

# for i in range(2):
#     row = []
#     for j in range(2):
#         row.append(matrix1[i][j] + matrix2[i][j])
#     result.append(row)

# for i in range(2):
#     for j in range(2):
#         print(result[i][j], end=" ")
#     print()