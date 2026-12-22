let name = document.getElementById("name")
let email = document.getElementById("email")
let msg = document.getElementById("msg")

name.value = localStorage.getItem("name") || ""
email.value = localStorage.getItem("email") || ""
msg.value = localStorage.getItem("msg") || ""

name.addEventListener("input",()=>{
    localStorage.setItem("name",name.value)
})
email.addEventListener("input",()=>{
    localStorage.setItem("email",email.value)
})
msg.addEventListener("input",()=>{
    localStorage.setItem("msg",msg.value)
})