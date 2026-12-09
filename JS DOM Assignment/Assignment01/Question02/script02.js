let heading = document.getElementById("head")
let button = document.getElementById("btn")
button.addEventListener("click",styleChange)

function styleChange(){
    heading.style.backgroundColor = "orange"
    heading.style.color = "darkblue"
    heading.style.fontSize = "60px"
}