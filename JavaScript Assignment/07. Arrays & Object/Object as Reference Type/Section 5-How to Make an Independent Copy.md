# Section 5: How to Make an Independent Copy

Q1) What will be the output of the following code? Why?

```javascript
var s1 = { name: "Harsh", marks: 88 };
var s2 = {};
s2.name = s1.name;
s2.marks = s1.marks;
s2.marks = 95;
console.log(s1.marks); // 88
console.log(s2.marks); // 95
```

Q2) Explain the difference between a reference copy and a manual independent copy of an object. Why does the manual method keep the two objects separate?

=> A reference copy gives the address of the original object keeping it's ID same while a manual copy creates an object with same values but a different ID

Q3) 3. Given this object:

```javascript
var original = { name: "Riya", marks: 92 };
var copy = original;
copy.name = "Hani";
console.log(original)

var manual = {}
manual.name = original.name
manual.marks = original.marks
manual.name = "Disha"
console.log(original)
```

First create a reference copy and show that changing it affects the original. Then create a manual independent copy and show that changing the manual copy leaves the original untouched.

Q4) Write a small function that receives an object and returns a new object with the same property values (manual copy). Call the function with a student object, change a property in the returned object, and prove the original object was not modified.

```js
function copyObj(obj){
    let newObj = {}

    for (let key in obj){
        newObj[key] = Obj[key]
    }

    return newObj
}

let student = {
    name: "Smith",
    age: 18,
    rollNo: 48,
    course: "LLB"
}

let copied = copyObj(student)
copied.name = "Geeta"
console.log(student)
console.log(copied)
```
