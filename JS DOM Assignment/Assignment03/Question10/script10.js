let dis = document.getElementById("dis")
let h3 = document.getElementById("h3")

let num = 4.95
localStorage.setItem("number",num)

dis.innerHTML = JSON.parse(localStorage.getItem("number")) || 0
h3.innerHTML = typeof JSON.parse(localStorage.getItem("number"))