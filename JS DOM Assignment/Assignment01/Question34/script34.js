let dis = document.getElementById("dis")
let form = document.getElementById("form")
let inp = document.getElementById("inp")
form.addEventListener("submit",(e)=>{
    e.preventDefault()
    if (inp.value>=18){
        dis.innerHTML = "Eligible"
    }else{
        dis.innerHTML = "Not eligible"
    }
})