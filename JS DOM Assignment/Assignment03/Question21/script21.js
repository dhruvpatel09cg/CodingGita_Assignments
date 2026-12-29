let small = document.getElementById("sma")
let medium = document.getElementById("med")
let large = document.getElementById("lar")
let para = document.getElementById("para")

small.addEventListener("click",()=>{
    para.style.fontSize = "small"
})

medium.addEventListener("click",()=>{
    para.style.fontSize = "medium"
})

large.addEventListener("click",()=>{
    para.style.fontSize = "large"
})