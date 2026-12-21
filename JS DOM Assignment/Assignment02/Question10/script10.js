let form = document.getElementById("form")
let inp = document.getElementById("inp")
let me = document.getElementById("me")

inp.value = localStorage.getItem("email") || ""

form.addEventListener("submit",()=>{
    if (me.checked){
        localStorage.setItem("email",inp.value)
    }else{
        localStorage.removeItem("email")
    }
})