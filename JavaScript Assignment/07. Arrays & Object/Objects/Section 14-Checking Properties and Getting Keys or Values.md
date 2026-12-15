# Section 14: Checking Properties & Getting Keys / Values

Q1) Check whether a property named `"age"` exists in an object using the `in` operator.

```js
let person = {
    name: "Dhruv",
    age: 17
}
console.log("age" in person)
```

Q2) Use `Object.keys()` to print all keys of an object.

```js
let person = {
    name: "Dhruv",
    age: 17,
    city: "Ahmedabad"
}

console.log(Object.keys(person))
```

Q3) Use `Object.values()` and `Object.entries()` on the same object and print both results.

```js
let person = {
    name: "Dhruv",
    age: 17,
    city: "Ahmedabad"
}

console.log(Object.values(person))
console.log(Object.entries(person))
```

Q4) Write code that prints the value of a property only if it exists, otherwise prints “Not found”.

```js
let person = {
    name: "Dhruv",
    city: "Ahmedabad"
}

if ("age" in person) {
    console.log(person.age)
}
else {
    console.log("Not found")
}
```

Q5) Create an object and write a program that prints the number of properties it has using `Object.keys()`.

```js
let person = {
    name: "Om",
    age: 18,
    city: "surat",
    laptop: "DELL"
}
console.log(Object.keys(person).length)
```
