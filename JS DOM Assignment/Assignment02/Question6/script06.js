let toDo = ["Gym", "Assignment", "Interview"]

function saveTodos(todosArray){
    localStorage.setItem("toDo",JSON.stringify(todosArray))
}
saveTodos(toDo)

function getTodos(){
    let arr = JSON.parse(localStorage.getItem('toDo'))
    console.log(arr)
}
getTodos()