# Section 8: Nested Objects, Arrays of Objects & Complex Structures

Q1) Create a nested object for a student containing `name` and an `address` object (with `city` and `pincode`). Print the city.

```js
let student = {
    name: "Joseph",
    address: {
        city: "Vadnagar",
        pin: 384355
    }
}
console.log(student.address.city)
```

Q2) Create an array of 3 student objects (each with `name` and `marks`). Print the name of the second student.

```js
let students = [
    {name: "Jatin", marks: 95},
    {name: "Ishan", marks: 84},
    {name: "Tilak", marks: 85}
]
console.log(students[1].name)
```

Q3) Add a new student object to the array using `push()`. Then update the marks of the first student.

```js
let students = [
    {name: "Jatin", marks: 95},
    {name: "Ishan", marks: 84},
    {name: "Tilak", marks: 85}
]
students.push({name: "Rutu", marks: 94})
students[0].marks = 49
console.log(students[0])
```

Q4) Create a batch object that contains `batchName` and an array of student objects. Print the name of the first student.

```js
let batch = {
    batchName: "26 CSE batch",
    students: ["Nisha", "Naiya", "Neha", "Navya"]
}
console.log(batch.students[0])
```

Q5) Predict the output:

```javascript
var student = {
    name: "Rohan",
    address: { city: "Pune", pincode: 411001 }
};
console.log(student.address.city); // Pune
student.address.city = "Mumbai";
console.log(student.address.city); // Mumbai
```

Q6) Predict the output:

```javascript
var students = [
    { name: "Meera", marks: 88 },
    { name: "Kabir", marks: 76 }
];
students.push({ name: "Ananya", marks: 92 });
console.log(students[2].name); // Ananya
```

Q7) What is a nested object? How is an array of objects useful in real-life applications? Give one example.

=> A nested object is an object placed inside another object as the value of a property, while an array of object is an ordered list where every item is a structured object containing multiple properties.

In real world, while dealing with multiple items, an array of objects is useful. e.g. E-commerce cart.

```js
const cart = [
    {product: "Shoes", brand: "Nike", price: 10000},
    {product: "T-shirt", brand: "Puma", price: 3000},
    {product: "Mobile", brand: "Samsung", price: 30000}
]
```
