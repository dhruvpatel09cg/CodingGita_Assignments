let inp = document.getElementById("add")
let btn = document.getElementById("btn")
let list = document.getElementById("list")

btn.addEventListener("click",addTask)

function addTask(){
    if (inp.value!="" && inp.value.length>=3){
        let li = document.createElement("li")
        let del = document.createElement("button")
        list.append(li)
        li.innerHTML = inp.value
        inp.value = ""
        li.append(del)
        del.innerHTML = "Delete item"
        del.addEventListener("click",()=>{
            li.remove()
        })
    }
}