let msg = document.getElementById("msg")
document.addEventListener("keydown",(e)=>{
    if (e.key = "enter"){
        msg.innerHTML = "Enter key detected"
    }
})