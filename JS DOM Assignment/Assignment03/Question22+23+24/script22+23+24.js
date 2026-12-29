let nam = document.getElementById("name")
let feed = document.getElementById("feed")
let del = document.getElementById("del")

nam.addEventListener("input",()=>{
    localStorage.setItem("name",nam.value)
})

feed.addEventListener("input",()=>{
    localStorage.setItem("feedback",feed.value)
})

del.addEventListener("click",()=>{
    localStorage.removeItem("feedback")
    localStorage.removeItem("name")
    feed.value = ""
    nam.value = ""
})

nam.value = localStorage.getItem("name")||""
feed.value = localStorage.getItem("feedback")||""
