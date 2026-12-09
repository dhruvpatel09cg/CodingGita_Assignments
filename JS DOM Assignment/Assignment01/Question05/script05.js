// let btn = document.getElementById("btn")
// btn.addEventListener("click",showMsg)
let form = document.getElementById("form")
form.addEventListener("submit",showMsg)
let msg = document.getElementById("msg")
let inp = document.getElementById("name")

function showMsg(e){
    e.preventDefault()

    msg.innerHTML = `Thanks for submission`

    inp.value = ""
}