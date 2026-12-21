let btn = document.getElementById("btn")


let dark = true

btn.addEventListener("click",()=>{
    if (dark){
        document.body.style.backgroundColor = "black"
        localStorage.setItem("color", "black")
        dark = false
    }else{
        document.body.style.backgroundColor = "white"
        localStorage.setItem("color", "white")
        dark = true
    }
})

let color = localStorage.getItem("color")
document.body.style.backgroundColor = color