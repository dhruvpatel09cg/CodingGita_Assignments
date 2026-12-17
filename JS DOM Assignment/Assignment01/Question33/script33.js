let form = document.getElementById("form")
let dis = document.getElementById("dis")

form.addEventListener("submit",(e)=>{
    e.preventDefault()

    form.remove()

    dis.innerHTML = "Feedback received."
})