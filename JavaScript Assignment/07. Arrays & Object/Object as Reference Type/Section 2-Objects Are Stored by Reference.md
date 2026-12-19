# Section 2: Objects Are Stored by Reference

Q1) Predict the output of the following code:

```javascript
var student1 = { name: "Arvind", age: 18 };
var student2 = student1;
student2.name = "Chetan";
console.log(student1.name); // Chetan
console.log(student2.name); // Chetan
```

Q2) Explain what happens in memory when we assign one object variable to another variable. Why do both variables end up pointing to the same data?

=> Because assigning an object variable to other variable only stores the reference of the actual variable instead of copying its value.

Q3) Given this object:

```javascript
var profile = { name: "Vikram", age: 19, course: "CSE" };
var p1 = profile
var p2 = profile;
p2.name = "Karan"
console.log(profile)
```

Create two more variables that refer to the same object. Change the `course` using the third variable and print the object using the first variable.

Q4) Create one object and three different variables that all refer to it. Change different properties through different variables and print the final state of the object from any one of the variables.

```js
let user = {
    name: "Sanju",
    age: 24,
    course: "BBA"
};
let person = user;
let student = user;
let profile = user;
person.name = "Shubh"
student.age = 22
profile.course = "BCA"
console.log(user)
```
