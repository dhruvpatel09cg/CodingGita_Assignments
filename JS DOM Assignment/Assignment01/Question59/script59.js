let inp = document.getElementById("add")
let btn = document.getElementById("btn")
let list = document.getElementById("cont")

btn.addEventListener("click",addTask)

function addTask(){
    if (inp.value!="" && inp.value.length>=3){
        let del = document.createElement("button")
        let div = document.createElement("div")
        div.style.height = "80px"
        div.style.width = "200px"
        div.style.border = "1px solid black"
        list.append(div)
        div.innerHTML = inp.value
        inp.value = ""
        div.append(del)
        del.innerHTML = "Delete note"
        del.addEventListener("click",()=>{
            div.remove()
        })
    }
}