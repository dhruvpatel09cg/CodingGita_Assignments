# Section 3: Changes Affect the Same Object

Q1) What will be the output of this code? Explain briefly.

```javascript
var s1 = { name: "Arvind", marks: 78 };
var s2 = s1;
s2.marks = 90;
s1.name = "Arvind Patel";
console.log(s1); // { name: "Arvind Patel", marks: 90 }
console.log(s2); // { name: "Arvind Patel", marks: 90 }
```

=> As assigning object only stores reference the changes under any variable name will show same impact on original object.

Q2) Explain why changing a property through one reference also updates the value when accessed through another reference. What does this tell us about how many objects actually exist in memory?

=> Changing a property through one reference also updates the value when accessed through another reference as storing object data type stores reference to the same value. It tells that only one object actually exist under different names.

Q3) Given the following code, make changes so that both `name` and `marks` are updated using different variables, then print the final object:

```javascript
var student = { name: "Chirag", marks: 85 };
var display = student;
student.name = "Kartik"
display.marks = 98
console.log(display)
```

Q4)  Create an object, make a second reference, change a property through the second reference, then re-assign a brand new object to the second reference. Print both variables and explain which changes affected the original object.

```js
let product = {
    name: "Cricket Bat",
    brand: "SG",
    grains: 9
};
let item = product;
item.brand = "New Balance";
item = {
    name: "Cricket Ball",
    brand: "Dukes",
    color: "Red"
}
console.log(product)
console.log(item)
```

=> Changing the brand name with `item.brand` before assigning a brand new object to the second variable has affected the first object.
