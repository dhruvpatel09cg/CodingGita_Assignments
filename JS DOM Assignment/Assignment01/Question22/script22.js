let btn = document.getElementById("btn")
btn.addEventListener("click",showHide)

let isShown = true

function showHide(){
    if (isShown){
        btn.innerHTML = "Show"
        btn.style.backgroundColor = "red"
        isShown = false
    }else{
        btn.innerHTML = "Hide"
        btn.style.backgroundColor = "green"
        isShown = true
    }
}