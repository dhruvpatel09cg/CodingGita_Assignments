# Section 1: Reference Datatype & Value Datatype

Q1) Create a number variable `score` with value 85. Assign it to another variable `newScore`. Change `newScore` to 95. Print both variables and observe the result.

```js
let score = 85;
let newScore = score;
newScore = 95
console.log(score);
console.log(newScore)
```

Q2) Create an object `student` with properties `name: "Chetan"` and `age: 21`. Assign it to another variable `temp`. Change the name using `temp`. Print both variables.

```js
const student = {
    name: "Chetan",
    age: 21,
}
let temp = student
temp.name = "Shrey"
console.log(student)
console.log(temp)
```

Q3) Create an array `marks = [70, 80, 90]`. Assign it to another variable `copyMarks`. Add 95 to `copyMarks` using `push()`. Print both arrays.

```js
let marks = [70, 80, 90];
let copyMarks = marks;
copyMarks.push(95)
console.log(marks)
console.log(copyMarks)
```

Q4) Create a string variable `city = "Pune"`. Assign it to another variable `newCity`. Change `newCity` to `"Mumbai"`. Print both variables.

```js
let city = "Pune";
let newCity = city;
newCity = "Mumbai"
console.log(city);
console.log(newCity);
```

Q5) Predict the output of the following code and explain the reason:

```javascript
var a = 40;
var b = a;
b = 60;
console.log(a); // 40
console.log(b); // 60
```

Q6) Predict the output of the following code:

```javascript
var obj1 = { name: "Priya" };
var obj2 = obj1;
obj2.name = "Sneha";
console.log(obj1.name); // Sneha
```

Q7) What is the main difference between Value Datatype and Reference Datatype in JavaScript? Explain with one example of each.

=> Value datatype completely copies and stores it to another variable while Reference datatype just gives a reference to the original object.

```js
let name = "Abhi";
let newName = name
newName = "Vaibhav"
console.log(name, newName)

let product = {price : 20000}
let newProd = product;
newProd.price = 30000
console.log(product, newProd)
```
