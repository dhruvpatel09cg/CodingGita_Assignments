# Section 7: Shallow Copy vs Deep Copy

Q1) Create an object with a nested `address` object. Make a shallow copy using `Object.assign()`. Change the city in the copy and print the original object.

```js
let data = {
    name: "Sanvi",
    age: 24,
    address: {
        city: "Nagpur",
        PIN: 395852
    }
}
let user = Object.assign({}, data)
user.address.city = "Rome";
console.log(data)
```

Q2) Create the same nested object. Make a deep copy using `JSON.parse(JSON.stringify())`. Change the city in the deep copy and print the original.

```js
let data = {
    name: "Sanvi",
    age: 24,
    address: {
        city: "Nagpur",
        PIN: 395852
    }
}
let user = JSON.parse(JSON.stringify(data))
user.address.city = "Rome";
console.log(data)
```

Q3) Create an object containing an array. Make a shallow copy and push a new element into the array through the copy. Check the original.

```js
let student = {
    name: "Amar",
    marks: [95, 96, 75]
}
let obj = Object.assign({}, student)
obj.marks.push(85)
console.log(student.marks)
```

Q4) Create a nested object and make both shallow and deep copies. Modify both copies and compare the effect on the original.

```js
let data = {
    name: "Sanvi",
    age: 24,
    address: {
        city: "Nagpur",
        PIN: 395852
    }
}
let user = Object.assign({},data)
user.address.city = "Rome";
let profile = JSON.parse(JSON.stringify(data))
profile.address.PIN = 123456;
console.log(data)
```

Q5) Predict the output:

```javascript
var original = { name: "Priya", address: { city: "Surat" } };
var shallow = Object.assign({}, original);
shallow.address.city = "Ahmedabad";
console.log(original.address.city); // Ahmedabad
```

Q6) Predict the output:

```javascript
var original = { name: "Priya", address: { city: "Surat" } };
var deep = JSON.parse(JSON.stringify(original));
deep.address.city = "Rajkot";
console.log(original.address.city); // Surat
```

Q7) What is the difference between Shallow Copy and Deep Copy? When should we prefer a deep copy?

=> Shallow copy means copying only the first level of an object so changing in nested part of these copies will affect the original object while Deep copy copies all levels including nested objects and arrays so changing in it doesn't affect the original objects.

We should prefer deep copy when we are copying an object with nested objects and arrays in it.
