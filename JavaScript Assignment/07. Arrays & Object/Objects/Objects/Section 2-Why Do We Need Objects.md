# Section 2: Why Do We Need Objects?

Q1) Convert these three variables into one object: name = "Rahul", age = 20, city = "Delhi".

```js
const name = "Rahul";
const age = 20;
const city = "Delhi";
const person = { name, age, city };
```

Q2) Create one object to store details of a product (name, price, and availability).

```js
const product = {
    name : "Laptop",
    price : 200000,
    isAvailable : false
}
```

Q3) Explain in one or two lines why using an object is better than using many separate variables.

=> Using object is better than using many separate variable because it allows us to access all the properties of a specific thing by calling it once rather than calling all the variables one-by-one.

Q4) Create objects for a student and a book. Show how related data is grouped together.

```js
const student = {
    name : "Kush",
    rollNo : 23,
    marks = [24, 54, 76, 96]
}

const book = {
    title : "400 Days",
    author : "Chetan Bhagat",
    genre : "Crime mystery"
}
```

Q5) Given five separate variables about a car, convert them into a single well-structured object.

```js
let brand = "Toyota"
let name = "LC300"
let fuelType = "Diesel"
let color = "Black"
let engine = "2.4L Turbo"

let car = {brand, name, fuelType, color, engine}
```
