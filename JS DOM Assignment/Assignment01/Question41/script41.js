let dis = document.getElementById("dis")
let inc = document.getElementById("inc")
let dec = document.getElementById("dec")
let res = document.getElementById("res")

let count = 0
function update(){
    if (count>=0){
        dis.style.color = "green"
    }else{
        dis.style.color = "red" 
    }
}
inc.addEventListener("click",()=>{
    count++
    dis.innerHTML = count
    update()
})

dec.addEventListener("click",()=>{
    count--
    dis.innerHTML = count
    update()
})

res.addEventListener("click",()=>{
    count = 0
    dis.innerHTML = count
    update()
})