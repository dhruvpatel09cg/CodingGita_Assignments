let btn = document.getElementById("btn")
let para = document.getElementById("para")

let isDark = false

btn.addEventListener("click",()=>{
    if (isDark){
        document.body.style.backgroundColor = "white"
        para.style.color = "black"
        isDark = false
    }else{
        document.body.style.backgroundColor = "black"
        para.style.color = "white"
        isDark = true
    }
})