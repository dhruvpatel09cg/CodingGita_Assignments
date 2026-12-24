# Section 6: JSON

Q1) Create a JavaScript object with `name`, `age`, and `city`. Convert it into a JSON string using `JSON.stringify()` and print it.

Q2) Take the JSON string from the previous question and convert it back to an object using `JSON.parse()`. Print the name.

```js
let data = {
    name: "Aarnav",
    age: 24,
    city: "Mehsana"
}
let string = JSON.stringify(data)
console.log(string)

let revert = JSON.parse(string)
console.log(revert)
```

Q3) Create an object, convert it to JSON, and then parse it back. Change one property in the parsed object and print both.

```js
let data = {
    name: "Aarnav",
    age: 24,
    city: "Mehsana"
}
let string = JSON.stringify(data)

let revert = JSON.parse(string)
revert.name = "Heer"
console.log(data)
console.log(revert)
```

Q4) Write a JSON string manually (with name and marks) and convert it into a JavaScript object. Print the marks.

```js
let json = `{"name":"Kashyap","marks":90}`
let obj = JSON.parse(json)
console.log(obj.marks)
```

Q5) Predict the output:

```javascript
var student = { name: "Sneha", marks: 91 };
var str = JSON.stringify(student);
console.log(str); // '{ "name": "Sneha", "marks": 91 }'
```

Q6) Predict the output:

```javascript
var jsonStr = '{"name":"Ravi","age":23}';
var obj = JSON.parse(jsonStr);
console.log(obj.name); // Ravi
```

Q7) What is the main difference between a JavaScript object and JSON? Why can’t we store functions in JSON?

=> JS is a programming language which may store values in different datatype and performs operations on them while JSON is a format to store or share data between backend and frontend. In JSON, everything stored in string form so we can't store a function in JSON.
