let plus = document.getElementById("add")
plus.addEventListener("click",add)

let minus = document.getElementById("sub")
minus.addEventListener("click",subtract)

let reset = document.getElementById("re")
reset.addEventListener("click",zero)

let number = document.getElementById("num")

let initial = 0

function add(){
    initial+=1
    number.innerHTML = initial

    if (initial>=0){
        number.style.color = "green"
    }else{
        number.style.color = "red"
    }
}

function subtract(){
    initial-=1
    number.innerHTML = initial

    if (initial>=0){
        number.style.color = "green"
    }else{
        number.style.color = "red"
    }
}

function zero(){
    initial = 0
    number.innerHTML = initial
}