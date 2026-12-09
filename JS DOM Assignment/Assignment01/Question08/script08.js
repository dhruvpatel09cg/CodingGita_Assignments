let txt = document.getElementById("head")
let clc = document.getElementById("btn")
clc.addEventListener("click",mode)

let dark = false

function mode(){
    if (dark==false){
        document.body.style.backgroundColor = "Black"
        txt.style.color = "white"
        txt.innerHTML = "Click the button to change to light mode"
        clc.innerHTML = "Light Mode"
        clc.style.backgroundColor = "white"
        clc.style.color = "black"
        dark = true
    }else{
        document.body.style.backgroundColor = "inherit"
        txt.style.color = "inherit"
        txt.innerHTML = "Click the button to change to dark mode"
        clc.innerHTML = "Dark Mode"
        clc.style.backgroundColor = "black"
        clc.style.color = "white"
        dark = false
    }
}