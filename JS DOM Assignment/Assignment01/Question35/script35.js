let list = document.getElementById("list")
let form = document.getElementById("form")
let comment = document.getElementById("comment")

form.addEventListener("submit",(e)=>{
    e.preventDefault()

    let li = document.createElement("li")
    list.append(li)

    li.innerHTML = comment.value

    comment.value = ""
})