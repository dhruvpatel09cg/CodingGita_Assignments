# Section 6: Updating Property Values

Q1) Update the age of a student object and print the object.

```js
const student = {
    name : "Yashika",
    age : 13
}
student.age = 16
console.log(student)
```

Q2) Update one property using dot notation and another using bracket notation.

```js
const person = {
    name : "Teena",
    gender : "Female"
}
person.name = "Rohit"
person["gender"] = "Male"
console.log(person)
```

Q3) Create an object, print it, update two properties, and print it again to show the changes.

```js
const teacher = {
    name : "Ellis",
    subject : "Geography"
}
console.log(teacher)
teacher.name = "William"
teacher.subject = "Economics"
console.log(teacher)
```

Q4) Change the value of a property that was originally a number into a string and observe the result.

```js
const player = {
    name : "Quinton",
    uid : 87356
}
player.uid = "3XO89"
console.log(player)
```

Q5) Write a small program that updates properties of an object based on user-defined new values.

```js
let key = "name"
const player = {
    name : "Hani",
    level : 74
}
player[key] = "Disha"
console.log(player)
```
