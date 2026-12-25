let h2 = document.getElementById("h2")
let h3 = document.getElementById("h3")

let siblings = 2;

localStorage.setItem("siblings", JSON.stringify(siblings));

let result = JSON.parse(localStorage.getItem("siblings"));

h2.innerHTML = result
h3.innerHTML = typeof result
console.log(result);
console.log(typeof result);