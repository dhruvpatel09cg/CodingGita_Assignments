# includes()

Q1) Create an array of your friends’ names. Check whether a particular name is present using `includes()` and print a suitable message.

```js
const friends = ["Joy", "Om", "Fenil", "Jaspal", "Kush"];
console.log(friends.includes("Joy"))
```

Q2) Create an array of numbers `[11, 22, 33, 44]`. Check if 33 and 55 are present using `includes()`.

```js
const nums = [11, 22, 33, 44];
console.log(nums.includes(33))
console.log(nums.includes(55))
```

Q3) Create an array of 4 subjects. Use `includes()` to check for one subject that exists and one that does not.

```js
const sub = ["JS", "Figma", "CSS", "HTML"]
console.log(sub.includes("Python"))
```

Q4) What does `includes()` return?

=> `includes()` returns a boolean value which tells whether the element is present or not.

Q5) Does `includes()` work the same way for both numbers and strings?

=> If there are two arrays one made of numbers and other of string the property `includes()` work exactly the same in the same ways but if we are talking about datatypes string and number, `includes()` throws an error on using on number.
