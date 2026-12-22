# Level 1: Basic List Understanding

# Q1
# accounts = [[2, 8, 1], [4, 3, 5], [9, 1, 1]]
# wealth = 0
# for i in range(len(accounts)):
#     money = sum(accounts[i])
#     if money>wealth:
#         wealth = money
# print(wealth)

# bank = []
# for i in range(0,5):
#     customer = list(map(int, input("Enter Amount:").split(",")))
#     bank.append(customer)
# print(bank)

# wealth = 0
# rich = 0
# for i in range(len(bank)):
#     money = sum(bank[i])
#     if money>wealth:
#         wealth = money
#         rich = i+1
# print(rich,"is richest with wealth",wealth)

# Q2
# nums = [1, 2, 3, 1, 1, 3]
# count = 0
# for i in range(len(nums)):
#     for j in range(i+1,len(nums)):
#         if nums[i]==nums[j] and i<j:
#             count+=1
# print(count)

# Q3
nums = [1, 2, 3, 1, 1, 3]
