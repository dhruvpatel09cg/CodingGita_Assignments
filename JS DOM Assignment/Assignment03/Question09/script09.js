let dis = document.getElementById("dis")
let btn = document.getElementById("btn")

dis.innerHTML = JSON.parse(localStorage.getItem("score")) || 0

let count = JSON.parse(localStorage.getItem("score")) || 0

btn.addEventListener("click",()=>{
    count+=10
    dis.innerHTML = count
    localStorage.setItem("score", count)
})