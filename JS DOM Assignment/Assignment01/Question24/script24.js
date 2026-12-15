let status = document.getElementById("status")
let btn = document.getElementById("btn")

isOnline = false

btn.addEventListener("click",()=>{
    if (isOnline){
        status.innerHTML = "Offline"
        status.style.color = "gray"
        isOnline = false
    }else{
        status.innerHTML = "Online"
        status.style.color = "green"
        isOnline = true
    }
})