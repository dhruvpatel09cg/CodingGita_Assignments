let para = document.getElementById("para")
let btn = document.getElementById("btn")
let box = document.getElementById("div")
btn.addEventListener("click",change)

let a = 0
function change(){
    if (a%2==0){
        box.style.backgroundColor = "red"
        para.innerHTML = `2nd color`
        a++
    }else{
        box.style.backgroundColor = "darkgoldenrod"
        para.innerHTML = `1st Color`
        a++
    }
}