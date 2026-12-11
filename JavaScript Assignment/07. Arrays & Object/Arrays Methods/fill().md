# fill()

Q1) Create an array of 6 numbers and fill the entire array with the value `10`.

```js
let nums = [1, 2, 3, 4, 5, 6];
nums.fill(10)
console.log(nums)
```

Q2) Create `[1, 2, 3, 4, 5]` and fill it with `0`. Print the result.

```js
let arr = [1, 2, 3, 4, 5];
arr.fill(0)
console.log(arr)
```

Q3) Create an array of 4 elements and fill it with the string `"Hello"`.

```js
let info = ["Max", 23, "NYC", "USA"]
info.fill("Hello")
console.log(info)
```

Q4) Does `fill()` change the original array?

=> Yes, `fill()` changes the original array.

Q5) Can `fill()` change only a part of the array?

=> Yes, `fill()` can change a part of the array using `array.fill(value, start, end)`
