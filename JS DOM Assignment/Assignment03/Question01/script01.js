let inp = document.getElementById("inp")
let btn = document.getElementById("save")
let dis = document.getElementById("dis")

inp.addEventListener("input",()=>{
    localStorage.setItem("favColor",inp.value)
})
btn.addEventListener("click", ()=>{
    document.body.style.backgroundColor = localStorage.getItem("favColor")
})
document.body.style.backgroundColor = localStorage.getItem("favColor")