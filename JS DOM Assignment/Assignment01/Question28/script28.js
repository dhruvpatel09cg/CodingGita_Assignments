let inp = document.getElementById("inp")
let dis = document.getElementById("dis")

inp.addEventListener("input",()=> {
    let count = inp.value.length

    dis.innerHTML = count

    if (count>25){
        inp.style.borderColor = "orange" 
    }else{
        inp.style.borderColor = "black"
    }
})