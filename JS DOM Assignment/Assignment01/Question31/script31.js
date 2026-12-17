let form = document.getElementById("form")
let dis = document.getElementById("dis")
let inp = document.getElementById("inp")

form.addEventListener("submit",(e)=>{
    e.preventDefault()

    let name = inp.value
    dis.innerHTML = `Thank you, ${name}!`

    inp.value = ""
})