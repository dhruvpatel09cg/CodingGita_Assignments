let box = document.getElementById("box")
document.addEventListener("keydown",(e)=>{
    if (e.key=="ArrowRight"){
        box.style.marginLeft = "10px"
    }
})