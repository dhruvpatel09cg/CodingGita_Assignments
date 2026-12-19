# Section A: Lambda Functions

# Q1
# greet = lambda: "Welcome to Python"
# print(greet())

# Q2
# square = lambda num: num**2
# print(square(5))

# Q3
# smaller = lambda n1, n2: (n1 if n1<n2 else n2)
# print(smaller(94, 53))

# Section B: Sorting with sorted()

# Q4
# numbers = [8, 3, 6, 1, 9, 2]
# arr = sorted(numbers)
# print(arr)

# Q5
# word = "banana"
# new = sorted(word)
# print(new)

# Q6
# numbers = [42, 15, 31, 28, 53, 14]
# arr = sorted(numbers, key= lambda i: i%10)
# print(arr)

# Q7
# words = ["elephant", "cat", "tiger", "ox", "lion"]
# arr = sorted(words, key=lambda i: len(i))
# print(arr)

# Section C: map() and join()

# Q8
# word = "hello"
# up = "".join(map(lambda ch:ch.upper(), word))
# print(up)

# Q9
# numbers = [5, 12, 20, 7]
# new = list(map(lambda num: num+10, numbers))
# print(new)

# Q10
# numbers = [10, 20, 30, 40]
# string = "-".join(map(lambda num: str(num), numbers))
# print(string)

# Q11
# word = "CODE"
# newWord = "_".join(map(lambda ch: ch, word))
# print(newWord)

# Q12
# words = ["apple", "banana", "mango"]
# up = list(map(lambda word: word.upper(), words))
# print(up)

# Q13
# words = ["cat", "elephant", "dog", "tiger"]
# lens = list(map(lambda word: len(word), words))
# print(lens)

# Section D: filter() with lambda

# Q14
# word = "education"
# vows = "".join(filter(lambda i: i in "aeiou", word))
# print(vows)

# Q15
# numbers = [11, 20, 15, 8, 7, 14, 9, 6]
# evens = list(filter(lambda num: num%2==0, numbers))
# print(evens)

# Q16
# words = ["apple", "banana", "orange", "grapes", "umbrella", "kiwi"]
# start_vows = list(filter(lambda word: word[0] in "aeiou", words))
# print(start_vows)

# Q17
# numbers = [12, 75, 50, 91, 34, 60, 49]
# result = list(filter(lambda x: x > 50, numbers))
# print(result)

# Q18
# words = ["pen", "apple", "book", "orange", "sun", "grapes"]
# result = list(filter(lambda x: len(x) > 4, words))
# print(result)

# Section E: Combining filter(), map() and join()

# Q19
# numbers = [5, 12, 8, 25, 10, 31, 7, 16]
# res = ",".join(map(str,filter(lambda i: i>10, numbers)))
# print(res)

# Q20
# numbers = [3, 8, 11, 14, 5, 20, 7, 22]
# res = "-".join(map(str, filter(lambda i: i%2==0, numbers)))
# print(res)