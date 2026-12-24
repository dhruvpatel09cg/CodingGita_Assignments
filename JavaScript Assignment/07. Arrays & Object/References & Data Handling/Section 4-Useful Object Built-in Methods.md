# Section 4: Useful Object Built-in Methods

Q1) Create an object `student` with three properties. Use `Object.keys()` and print all property names.

```js
let student = {
    name: "Dax",
    rollNo: 24,
    marks: 94
}
console.log(Object.keys(student))
```

Q2) Create an object and use `Object.values()` to print all values.

```js
let student = {
    name: "Dax",
    rollNo: 24,
    marks: 94
}
console.log(Object.values(student))
```

Q3) Create an object and use `Object.entries()` to print all key-value pairs using a loop.

```js
let student = {
    name: "Dax",
    rollNo: 24,
    marks: 94
}
let entries = Object.entries(student);

for (let i = 0; i < entries.length; i++) {
    console.log(entries[i][0] + " : " + entries[i][1]);
}
```

Q4) Create two objects. Use `Object.assign()` to copy properties from both into a new empty object and print the result.

```js
let obj1 = {name: "Hani", age:23};
let obj2 = {name: "Rahi", age:53, city: "LA"}
let emp = Object.assign({},obj1,obj2)
console.log(emp)
```

Q5) Predict the output:

```javascript
var car = {
    brand: "Tata",
    model: "Nexon",
    info: function() {
        console.log(this.brand + " " + this.model);
    }
};
car.info(); // Tata Nexon
```

Q6) Predict the output:

```javascript
var user = { name: "Rohan", age: 22 };
console.log("name" in user); // true
console.log("city" in user); // false
```

Q7) What is the use of `this` keyword inside an object method? Explain with a small example.

=> The `this` keyword inside an object method refers to the object that is calling the method. It is used to access the object's properties and other method.

```js
let student = {
    name: "Akash",
    age: 20,
    display: function() {
        console.log(this.name);
        console.log(this.age);
    }
};
student.display();
```
