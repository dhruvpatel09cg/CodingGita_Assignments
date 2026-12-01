# sort()

Q1) Sort an array of 5 student names alphabetically and print the result.

```js
const students = ["Harry", "Neil", "Joe", "Alex", "David"]
students.sort()
console.log(students)
```

Q2) Create an array `["Dog", "Cat", "Elephant", "Ant"]` and sort it. Print the sorted array.

```js
const animals = ["Dog", "Cat", "Elephant", "Ant"]
animals.sort()
console.log(animals)
```

Q3) Create the array `[40, 100, 5, 25]` and sort it. Print the result.

```js
const nums = [40, 100, 5, 25];
nums.sort()
console.log(nums)
```

Q4) Why does `sort()` give an incorrect order for the numbers `[40, 100, 5, 25]`?

=> Using `sort()` on an array of numbers gives incorrect order as `sort()` checks ASCII value of first digit of all numbers and arranges them according to its result no matter the number is of how many digits.

Q5) Does `sort()` change the original array?

=> Yes, `sort()` changes the original array.
