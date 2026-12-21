let tasks = JSON.parse(localStorage.getItem("toDo")) || []

let inp = document.getElementById("inp")
let btn = document.getElementById("btn")
let list = document.getElementById("list")

tasks.forEach((task,index) => {
    let li = document.createElement("li")
    li.innerHTML = task
    list.append(li)
    let comp = document.createElement("button")
    comp.innerHTML = "Mark as Completed"
    comp.addEventListener("click",()=>{
        li.style.color = "green"
        comp.disabled = true
    })
    let del = document.createElement("button")
    del.innerHTML = "Delete Task"
    del.addEventListener("click",()=>{
        li.remove()
        tasks.splice(index,1)
    })
    li.append(comp,del)
});

btn.addEventListener("click",()=>{
    let li = document.createElement("li")
    li.innerHTML = inp.value
    list.append(li)
    let comp = document.createElement("button")
    comp.innerHTML = "Mark as Completed"
    comp.addEventListener("click",()=>{
        li.style.color = "green"
        comp.disabled = true
    })
    let del = document.createElement("button")
    del.innerHTML = "Delete Task"
    del.addEventListener("click",()=>{
        li.remove()
        let index = tasks.indexOf(li.firstChild.textContent)
        tasks.splice(index,1)
        localStorage.setItem("toDo", JSON.stringify(tasks))
    })
    li.append(comp,del)
    tasks.push(inp.value)
    localStorage.setItem("toDo",JSON.stringify(tasks))
    inp.value = ""
})