# splice()

Q1) Start with `["Jenil", "Mahir", "Arjun"]`. Use `splice()` to insert `"Krishna"` between Jenil and Mahir.

```js
let names = ["Jenil", "Mahir", "Arjun"];
names.splice(1, 0, "Krishna")
console.log(names)
```

Q2) Create `[10, 20, 30, 40, 50]`. Remove two elements starting from index 1 and insert a new number at that position. Print the final array.

```js
let arr = [10, 20, 30, 40, 50];
arr.splice(1,2,58)
console.log(arr)
```

Q3) Create `[100, 200, 300]`. Use `splice()` to replace 200 with 250 and print the array.

```js
let arr = [100, 200, 300];
arr.splice(1,1,250)
console.log(arr)
```

Q4) What is the main difference between `slice()` and `splice()`?

=> The main difference between `slice()` and `splice()` is that `slice()` returns a shallow copy of part of an array while `splice()` completely modifies the original array by removing, replacing or adding element.

Q5) Does `splice()` change the original array?

=> `splice()` changes the original array.
