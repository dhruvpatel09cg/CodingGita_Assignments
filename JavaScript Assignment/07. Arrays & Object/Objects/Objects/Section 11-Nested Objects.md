# Section 11: Nested Objects

Q1) Create a student object that contains an `address` object with `city` and `pincode`.

```js
const student = {
    name: "Tejasvi",
    adress: {
        city: "Jaipur",
        pincode: 395550
    }
}
```

Q2) Access and print the city from a nested address object.

```js
const student = {
    name: "Tejasvi",
    address: {
        city: "Jaipur",
        pincode: 395550
    }
}
console.log(student.address.city)
```

Q3) Create a company object with a nested address and an array of employees.

```js
const company = {
    name: "ABC Industries",
    address: {
        city: "Delhi",
        pin: 375043
    },
    employees: ["Yash", "Raj", "Aston"]
}
```

Q4) Use a `for...in` loop to print all properties of a nested object.

```js
const company = {
    name: "ABC Industries",
    address: {
        city: "Nadiad",
        state: "Gujarat",
        pin: 375043
    },
    employees: ["Yash", "Raj", "Aston"]
}
for (const key in company.address){
    console.log(key,":",company.address[key])
}
```

Q5) Create a deeply nested object (object inside object inside object) and access the innermost value.

```js
const bowler = {
    name: "Bhuvneshwar",
    qualities: {
        death: "Yorker",
        swing: {
            direction : "Inswing"
        }
    }
}
console.log(bowler.qualities.swing.direction)
```
