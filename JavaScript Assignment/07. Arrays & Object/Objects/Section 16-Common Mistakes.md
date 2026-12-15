# Section 16: Common Mistakes

Q1) Show the wrong and correct way of accessing a property when the key is stored in a variable.

```js
let student = {
    name: "Dhruv",
    age: 17,
    city: "Ahmedabad"
}
let key = "age"

console.log(student.key) // wrong

console.log(student[key]) // correct
```

Q2) Create an object that has a property with a space in its key and access it correctly

```js
let student = {
    name: "Dhruv",
    "full name": "Dhruv Patel",
    age: 17
}

console.log(student["full name"])
```

Q3) Explain why we should not depend on the order of properties in an object. Give a short example.

=> JavaScript objects store data in key-value pairs. So we should not depend on property order when our program requires a specific sequence.

```js
let student = {
    name: "Dhruv",
    age: 17,
    marks: 85
}

console.log(Object.keys(student))
```

Q4) Write code that incorrectly uses `this` and then correct it.

```js
let student = {
    name: "Dhruv",

    showName: function() {
        console.log(this.name)
    }
}
// console.log(this.name) // wrong
student.showName()
```

Q5) Identify and fix three common mistakes in a given incorrect object-related code snippet (you can create the incorrect code yourself).

```js
let student = {
    name: "Dhruv",
    age: 17,
    "full name": "Dhruv Patel", // "" for space in key
    showName: function() {
        console.log(this.name)
    }
}

let key = "age"

console.log(student[key]) // use bracket notation for variable key

// showName: function() {
//     console.log(this.name)
// }
student.showName() // we should call function here not declaration
```
