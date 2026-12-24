# Section 2: Call by Value & Call by Reference (Call by Sharing)

Q1)  Write a function `updateNumber` that takes a number and sets it to 100 inside the function. Call the function with a variable and print the variable after calling.

```js
function updateNumber(num){
    num=100
    console.log(num)
}
let a = 50;
updateNumber(a)
console.log(a)
```

Q2) Write a function `updateStudent` that takes a student object and changes its `marks` to 95. Call the function and print the original object.

```js
function updateStudent(student){
    student.marks = 95;
    return student
}
let data = {
    name: "Arya",
    marks: 34
}
console.log(updateStudent(data))
console.log(data)
```

Q3) Create a function that receives an array and adds a new element `"JavaScript"` to it. Call the function and print the original array.

```js
function updateArr(arr){
    arr.push("Javascript")
    return arr
}
let subs = ["HTML", "CSS"];
console.log(updateArr(subs))
console.log(subs)
```

Q4) Write a function that receives an object and tries to reassign a completely new object to the parameter. Check whether the original variable changes or not.

```js
function objOperation(obj){
    obj = {name: "Emma", age: 23}
    return obj
}
let student = {name: "Krish", marks: 93}
console.log(objOperation(student))
console.log(student)
```

Q5) Predict the output:

```javascript
function change(x) {
    x = 200;
}
var num = 50;
change(num);
console.log(num); // 50
```

Q6) Predict the output:

```javascript
function update(obj) {
    obj.city = "Delhi";
}
var person = { city: "Jaipur" };
update(person);
console.log(person.city); // Delhi
```

Q7) Why do we say that JavaScript has only “Call by Value” even when working with objects? What is meant by Call by Sharing?

=> JS is always Call by Value, even when working with objects because while working with objects the JS gets copy of the value of the reference.

Call by Sharing means when an object is passed to a function, the function receives a copy of the reference of that object.
