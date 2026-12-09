let div = document.getElementById("div")
div.addEventListener("keydown",color)

function color(e){
    if (e.key==` `){
        div.style.backgroundColor = "green"
    }else{
        div.style.backgroundColor = `yellow`
    }
}