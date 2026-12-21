let num = 25
let res = true

localStorage.setItem("num",JSON.stringify(num))
localStorage.setItem("result",JSON.stringify(res))

let num1 = JSON.parse(localStorage.getItem("num"))
let res1 = JSON.parse(localStorage.getItem("result"))

console.log(num1,typeof(num1))
console.log(res1,typeof(res1))