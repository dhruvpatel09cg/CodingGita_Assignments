let t1 = document.getElementById("t1")
let t2 = document.getElementById("t2")
let btn1 = document.getElementById("btn1")
let btn2 = document.getElementById("btn2")

let count1 = 0
let count2 = 0

btn1.addEventListener("click",()=>{
    count1++
    t1.innerHTML = count1
})

btn2.addEventListener("click", ()=>{
    count2++
    t2.innerHTML = count2
})