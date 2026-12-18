# Section 1: Primitive Types vs Reference Types

Q1) 1. Predict the output of the following code and explain your answer in one sentence:

```javascript
var x = 50;
var y = x;
y = 100;
console.log(x); // 50
console.log(y); // 100
```

=> As numbers are primitive datatype in JS their values are copied to separate variable and changing them will not affect other variable.

Q2)  Explain the difference between how primitive values and objects are stored in memory. Include what happens when we assign one variable to another in both cases.

=> Primitive datatypes values are copied as a stack while Non-Primitive datatypes reference is stored.

Q3)