let txt = document.getElementById("para")
let btn = document.getElementById("btn")
btn.addEventListener("click",changeTxt)

function changeTxt(){
    txt.innerHTML = "Button was clicked!"
}