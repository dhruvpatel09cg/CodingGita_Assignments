let msg = document.getElementById("msg")
let btn = document.getElementById("btn")
btn.addEventListener("click",message)

let isSuccessful = true

function message(){
    if (isSuccessful){
        msg.innerHTML = "An error occurred!"
        msg.style.color = "red"
        isSuccessful = false
    }else{
        msg.innerHTML = "Mission Successful!"
        msg.style.color = "green"
        isSuccessful = true
    }
}