localStorage.setItem("theme","Dark")

let dis = document.getElementById("dis")
let btn = document.getElementById("btn")
btn.addEventListener("click",()=>{
    theme = localStorage.getItem("theme")
    dis.innerHTML = `Theme: ${theme}`
})