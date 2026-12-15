let p1 = document.getElementById("p1")
let p2 = document.getElementById("p2")
let btn = document.getElementById("btn")
btn.addEventListener("click",()=>{
    p1.innerHTML = p2.innerHTML
})