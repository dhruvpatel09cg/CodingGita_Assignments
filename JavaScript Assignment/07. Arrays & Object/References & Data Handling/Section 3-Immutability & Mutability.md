# Section 3: Immutability & Mutability

Q1) Create an object `user` with `name: "Meera"`. Change the name to `"Ananya"` and print the object to show it is mutable.

```js
let user = {name: "Meera"};
user.name = "Ananya";
console.log(user)
```

Q2) Create an array `colors = ["Red", "Blue"]`. Add `"Green"` using `push()` and print the array.

```js
let colors = ["Red", "Blue"];
colors.push("Green");
console.log(colors)
```

Q3) Create an object `student` with `name` and `marks`. Use `Object.freeze()` on it. Try to change the marks and add a new property `city`. Print the object.

```js
let student = {
    name: "Sanjay",
    marks: 53
}
Object.freeze(student)
student.marks = 29;
student.age = 14
console.log(student)
```

Q4) Create an array `numbers = [10, 20, 30]`. Freeze it using `Object.freeze()`. Try to push 40 and change the first element. Print the array.

```js
let numbers = [10, 20, 30];
Object.freeze(numbers)
numbers.push(40)
numbers[0]=0
console.log(numbers)
```

Q5) Predict the output:

```javascript
var str = "Hello";
str[0] = "h";
console.log(str); // Hello
```

Q6) Predict the output:

```javascript
var book = { title: "JS" };
Object.freeze(book);
book.title = "JavaScript";
book.pages = 300;
console.log(book); // { title: "JS" }
```

Q7) What is the difference between mutable and immutable data? How can we make an object immutable in JavaScript?

=> Mutable data is that which can be modified after creation while immutable data can't be modified after their creation.

In JS, use `Object.freeze()` to make an object immutable.
