# slice()

Q1) From the array `[5, 10, 15, 20, 25, 30]`, extract elements from index 2 to 5 using `slice()`.

```js
let arr = [5, 10, 15, 20, 25, 30];
console.log(arr.slice(2,6))
```

Q2) Create `[10, 20, 30, 40, 50]`. Use `slice(1, 4)` and print both the new array and the original array.

```js
let arr = [10, 20, 30, 40, 50];
console.log(arr.slice(1, 4))
```

Q3) Create an array of 6 numbers. Extract the first 3 elements using `slice()` and print them.

```js
let arr = [1, 2, 3, 4, 5, 6];
console.log(arr.slice(0,3))
```

Q4) Does `slice()` modify the original array?

=> No, `slice` doesn't modifies the original array, it just gives a piece of it.

Q5) What happens if you omit the second argument in `slice()`?

=> If we omit the second argument(end index) in `slice()` it gives part from the starting index to the end  of an array.
