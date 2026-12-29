let light = document.getElementById("lig")
let dark = document.getElementById("dar")
let blue = document.getElementById("blu")

light.addEventListener("click",()=>{
    document.body.style.backgroundColor = "white"
    localStorage.setItem("color","white")
})

dark.addEventListener("click",()=>{
    document.body.style.backgroundColor = "black"
    localStorage.setItem("color","black")
})

blue.addEventListener("click",()=>{
    document.body.style.backgroundColor = "blue"
    localStorage.setItem("color","blue")
})

document.body.style.backgroundColor = localStorage.getItem("color")