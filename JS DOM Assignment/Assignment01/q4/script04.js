let dis = document.getElementById("count")
let inp = document.getElementById("txt")
inp.addEventListener("input",count)

function count(){
    let len = inp.value.length
    dis.innerHTML = len

    if (len>40){
        dis.style.color = "red"
    }else{
        dis.style.color = "black"
    }
}