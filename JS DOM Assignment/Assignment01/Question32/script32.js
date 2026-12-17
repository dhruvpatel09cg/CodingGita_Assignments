let form = document.getElementById("form")
let msg = document.getElementById("msg")
let email = document.getElementById("email")
let dis = document.getElementById("dis")

form.addEventListener("submit",(e)=>{
    e.preventDefault()

    let id = email.value
    let message = msg.value

    dis.innerHTML = `You've entered=><br>E-mail ID: <b>${id}</b><br>Message: <b>${message}</b>`

    email.value = ""
    msg.value = ""
})