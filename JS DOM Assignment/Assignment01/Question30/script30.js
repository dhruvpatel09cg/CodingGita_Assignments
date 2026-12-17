let inp = document.getElementById("inp")
let dis = document.getElementById("dis")

inp.addEventListener("input",()=>{
    let len = inp.value.length
    dis.innerHTML = len
    if (len>=40){
        dis.style.fontWeight = "bold"
    }
})