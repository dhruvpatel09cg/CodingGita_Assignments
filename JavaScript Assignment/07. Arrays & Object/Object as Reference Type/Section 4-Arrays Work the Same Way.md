# Section 4: Arrays Work the Same Way

Q1) Predict the output:

```javascript
var arr1 = [10, 20, 30];
var arr2 = arr1;
arr2.push(40);
arr1[0] = 100;
console.log(arr1); // [100, 20, 30, 40]
console.log(arr2); // [100, 20, 30, 40]
```

Q2) Explain why arrays behave like objects when assigned to another variable. What actually gets copied when we write `var b = a` where `a` is an array?

=> Just like objects, arrays are also an reference data type values which only stores the reference to the original variable.

Q3)  Given this array:

```javascript
var numbers = [5, 10, 15];
var nums = numbers;
numbers[0] = 58;
nums.push(48)
console.log(numbers)
```

Create a second reference to it. Change the value at index 0 and also add a new element using the second reference. Print the original array.

Q4) Create two variables that point to the same array. Modify the array using both variables in different ways (index change and adding an element). Print the array once at the end and confirm all changes are present.

```js
var nums = [1, 2, 3, 4, 5];
var arr1 = nums;
var arr2 = nums;
arr1[0]=4;
arr2.push(3)
console.log(nums)
```
