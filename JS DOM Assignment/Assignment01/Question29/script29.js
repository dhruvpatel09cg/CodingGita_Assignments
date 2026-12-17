let pass = document.getElementById("pass")
let dis = document.getElementById("dis")

pass.addEventListener("input",()=>{
    let len = pass.value.length
    dis.innerHTML = len
    if (len>=8){
        dis.style.color = "green"
    }else{
        dis.style.color = "black"
    }
})