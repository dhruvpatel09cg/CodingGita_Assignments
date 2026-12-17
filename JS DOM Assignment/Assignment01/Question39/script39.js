let msg = document.getElementById("mode")
document.addEventListener("keydown",(e)=>{
    if (e.key == "Escape"){
        document.body.style.backgroundColor = "black"
        msg.innerHTML = "Exit mode"
        msg.style.color = "white"
    }
})