# Section 6: Common Mistakes

Q1) Debug the following code. What is the common mistake and what is the actual output?

```javascript
var obj1 = { score: 50 };
var obj2 = obj1;
obj2.score = 80;
console.log(obj1.score); // 80
```

=> We are making a reference copy instead of manual copy.

Q2) Explain the four common mistakes related to object and array references mentioned in the notes. For each mistake, briefly state what developers usually assume versus what actually happens.

Explanation:
A. var obj2 = obj1; does not create a new object. => It just makes a reference copy which stores the address to the actual object.

B. Changing one variable affects the other. => To avoid this you should make a manual copy of an object.

C. obj1 === obj2 is true only if both point to the exact same object. => Exact same object here means not the two objects containing same properties but it means object with same ID.

D. Passing an object to a function allows the function to modify the original. => The function receives a copy of the object reference. Therefore, modifying the object's properties inside the function also modifies the original object.

Q3) Given this array:

```javascript
var list1 = [1, 2, 3];
var arr = list1
arr[0] = 0
console.log(list)

var list2 = []
list2.push(list1[0], list1[1], list1[2])
list2[0] = 5
console.log(list1)
console.log(list2)
```

First assign it to a second variable and modify it (showing the common mistake). Then create a correct independent copy by manually copying each element into a new array and prove the two arrays are now separate.

Q4) Write a function that receives an object and changes one of its properties. Call the function with a student object and then print the original object outside the function. Explain why the original object shows the change even though it was not returned from the function.

```js
let student = {
    name: "Dhruv",
    age: 17,
    city: "Kalol"
}
function changeName(obj){
    obj.name = "Folks"
    return obj
}
changeName(student)
```

=> Passing student object in the function will share its reference to it and changes made by functions reflects on the actual object.
