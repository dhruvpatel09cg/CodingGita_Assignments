let btn = document.getElementById("btn")
let dis = document.getElementById("dis")

let count = 0

btn.addEventListener("click",()=>{
    count++
    dis.innerHTML = count
    
    if (count>=20){
        dis.style.color = "gold"
    }else{
        dis.style.color = "black"
    }
})