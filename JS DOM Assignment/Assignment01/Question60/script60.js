let inp = document.getElementById("inp")
let add = document.getElementById("add")
let list = document.getElementById("list")

add.addEventListener("click", () => {
    if (inp.value != "") {
        let li = document.createElement("li")
        let btn = document.createElement("button")
        li.innerHTML = inp.value
        btn.innerHTML = "Complete"
        list.append(li)
        li.append(btn)
        inp.value = ""
        btn.addEventListener("click", () => {
            li.style.textDecoration = "line-through"
            li.style.color = "gray"
            btn.disabled = true
        })
    }
})