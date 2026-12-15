let box = document.getElementById("box")
let btn = document.getElementById("btn")
btn.addEventListener("click",lockUnlock)

let isLocked = true

function lockUnlock(){
    if (isLocked){
        box.innerHTML = "<h2>Unlocked</h2>"
        box.style.backgroundColor = "green"
        isLocked = false
    }else{
        box.innerHTML = "<h2>Locked</h2>"
        box.style.backgroundColor = "red"
        isLocked = true
    }
}