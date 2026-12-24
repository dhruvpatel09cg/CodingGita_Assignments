# Section 5: Copying Objects & Arrays

Q1) Create an object `s1` with `name` and `marks`. Create a copy using `Object.assign()`. Change the marks in the copy and print both objects.

```js
let s1 = {
    name: "Sanya",
    marks: 85
}
let s2 = Object.assign({},s1)
s2.marks = 95
console.log(s1);
console.log(s2);
```

Q2) Create an object and make a copy using the spread operator. Change the name in the copy and print both.

```js
let obj = {name: "Shraddha", age: 39}
let newObj = {...obj}
newObj.name = "Jaya"
console.log(obj)
console.log(newObj)
```

Q3) Create an array `arr1 = [10, 20, 30]`. Create a copy using `slice()`. Add 40 to the copy and print both arrays.

```js
let arr1 = [10, 20, 30];
let arr2 = arr1.slice()
arr2.push(40)
console.log(arr1)
console.log(arr2)
```

Q4) Create an array and make a copy using the spread operator. Change the first element of the copy and print both arrays.

```js
let arr1 = [1, 2, 3, 4, 5];
let arr2 = [...arr1];
arr2[0]=0;
console.log(arr1);
console.log(arr2)
```

Q5) Predict the output:

```javascript
var obj1 = { x: 10 };
var obj2 = Object.assign({}, obj1);
obj2.x = 20;
console.log(obj1.x); // 10
console.log(obj2.x); // 20
```

Q6) Predict the output:

```javascript
var a = [1, 2, 3];
var b = [...a];
b.push(4);
console.log(a); // [1, 2, 3]
console.log(b); // [1, 2, 3, 4]
```

Q7) What is the difference between copying an object using assignment (`=`) and using `Object.assign()` or spread operator?

=> Copying an object using assignment `=` only stores reference of the original object to the variable while using `Object.assign()` completely assigns all the values of the original object to the new variable.
