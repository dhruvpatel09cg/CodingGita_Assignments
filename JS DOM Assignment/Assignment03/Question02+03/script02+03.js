let inp = document.getElementById("age")
let dis = document.getElementById("dis")
let btn = document.getElementById("btn")
btn.addEventListener("click",()=>{
    localStorage.setItem("userAge",inp.value)
    dis.innerHTML = localStorage.getItem("userAge")
})
