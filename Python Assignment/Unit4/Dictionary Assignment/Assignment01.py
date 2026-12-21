# Q1
# n = int(input("Key-Value pairs in dictionary:"))
# dic = {}

# for i in range(n):
#     key = input(f"Enter key no. {i+1}:")
#     val = input(f"Enter value no. {i+1}:")
#     dic[key] = val
# print(dic)

# Q2
# dic = {'name': 'Ravi', 'city': 'Pune'}

# key = input("Enter key:")

# print(dic[key])

# Q3
# product = {'item': 'pen', 'price': 10}

# price = int(input("Enter new price:"))
# product['price'] = price
# print(product)

# Q4
# student = {'name': 'Mina'}

# key = input("Enter Key:")
# val = input("Enter Value:")

# student[key] = val
# print(student)

# Q5
# colors = {'red': '#f00', 'green': '#0f0', 'blue': '#00f'}

# key = input("Enter a key:")

# colors.pop(key)
# print(colors)

# Q6
# marks = {'Math': 90, 'Science': 85, 'English': 88}

# for i in marks:
#     print(i,marks[i])

# Q7
# profile = {'name': 'Arun', 'age': 20}
# print(profile.get("city", "unknown"))

# Q8
# cart = {'book': 120, 'pen': 15, 'bag': 500}

# total = 0

# for i in cart:
#     total+=cart[i]

# print(total)

# Q9
# dic1 = {'a': 1, 'b': 2}
# dic2 = {'b': 5, 'c': 3}
# print(dic1 | dic2)

# Q10
# li = ["apple", "pear", "apple", "mango", "pear", "apple"]
# count = {}

# for i in li:
#     if i in count:
#         count[i] += 1
#     else:
#         count[i] = 1

# print(count)

# Q11
# marks = {'Asha': 82, 'Ravi': 95, 'Mina': 88}

# high = 0
# top = ""
# for i in marks:
#     if marks[i]>high:
#         high = marks[i]
#         top = i

# print(top, high)

# Q12
# result = {'Asha': {'Math': 90, 'Science': 85}, 'Ravi': {'Math': 78, 'Science': 92}}

# name = input("Name:")
# sub = input("Subject:")

# print(result[name][sub])

# Q13
# data = {'Asha': 101, 'Ravi': 102, 'Mina': 103}
# new_data = {}

# for i in data:
#     new_data[data[i]]=i

# print(new_data)

# # Q14
# menu = {'tea': 40, 'coffee': 80, 'juice': 60, 'water': 20}

# bud = int(input("Enter Budget:"))
# affordable = []
# for i in menu:
#     if menu[i]>=bud:
#         affordable.append(i)

# affordable.sort()

# for j in affordable:
#     print(j)

# Q15
# data = {'Sales': ['Asha', 'Ravi'], 'Tech': ['Mina', 'Ravi']}
# new = {}

# for i in data:
#     for j in range(len(data[i])):
#         if data[i][j] in new:
#             new[data[i][j]]+=", "+i
#         else:
#             new[data[i][j]]=i

# for k in sorted(new):
#     print(k+": "+new[k])