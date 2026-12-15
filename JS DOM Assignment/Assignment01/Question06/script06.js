let div = document.getElementById("div")
document.addEventListener("keydown",color)

function color(e){
    let a = Math.floor(Math.random()*256)
    let b = Math.floor(Math.random()*256)
    let c = Math.floor(Math.random()*256)

    if (e.key==" "){
        div.style.backgroundColor = `rgb(${a},${b},${c})`
    }
}