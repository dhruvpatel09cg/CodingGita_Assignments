let tasks = JSON.parse(localStorage.getItem("toDo")) || []

let inp = document.getElementById("inp")
let btn = document.getElementById("btn")
let list = document.getElementById("list")

tasks.forEach((task) => {
    let li = document.createElement("li")
    li.innerHTML = task
    list.append(li)
})

btn.addEventListener("click",()=>{
    let li = document.createElement("li")
    list.append(li)
    tasks.push(inp.value)
    li.innerHTML = inp.value
    localStorage.setItem("toDo", JSON.stringify(tasks))
    inp.value = ""
})