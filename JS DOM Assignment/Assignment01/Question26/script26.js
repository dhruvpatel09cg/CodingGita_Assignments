let inp = document.getElementById("inp")
let dis = document.getElementById("dis")

inp.addEventListener("input",()=>{
    let count = inp.value.length
    dis.innerHTML = count

    if (count>35){
        dis.style.color = "red"
    }else{
        dis.style.color = "black"
    }
})