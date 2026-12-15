let inp = document.getElementById("ta")
let dis = document.getElementById("count")

inp.addEventListener("input",()=>{
    let count = inp.value.length
    dis.innerHTML = `Characters remaining: ${80-count}`
    if (80-count<15){
        dis.style.color = "red"
    }else{
        dis.style.color = "black"
    }
})