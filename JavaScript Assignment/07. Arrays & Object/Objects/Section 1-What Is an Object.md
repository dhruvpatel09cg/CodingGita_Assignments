# Section 1: What Is an Object?

Q1) Create an object named book with three properties: title, author, and pages.

```js
const book = {
    title : "Mrutyunjaya",
    author : "Shivaji Savant",
    pages : 598
}
```

Q2) Create an object that stores a string, a number, and a boolean value.

```js
const info = {
    name : "Bajju",
    age : 21,
    isStudent : true
}
```

Q3) Create an object named person that contains a string, a number, a boolean, an array, and a nested object.

```js
const person = {
    name : "Viraj",
    rollNo : 23,
    appearedInExam : true,
    marks : [45, 67, 98, 38, 99],
    address : {
        city : "Chennai",
        PIN : 365927,
        country : "India"
    }
}
```

Q4) Create an object that includes all six types of values: string, number, boolean, array, nested object, and a method.

```js
const person = {
    name : "Xavier",
    rollNo : 27,
    appearedInExam : true,
    marks : [45, 67, 98, 38, 99],
    address : {
        city : "London",
        PIN : 365927,
        country : "UK"
    },
    pincode(){
        return this.address.PIN
    }
}
```

Q5) Write an object named student that has a method returning a greeting message using the student’s name.

```js
const student = {
    name : "Zeel",
    greet : function(){
        return "Hello! "+this.name
    }
}
```
