let del = document.getElementById("del")
let dis = document.getElementById("dis")

localStorage.setItem("Name","Sweni")
localStorage.setItem("Hobby","Reading")
localStorage.setItem("Age",18)
localStorage.setItem("City","Mehsana")

del.addEventListener("click",()=>{
    localStorage.removeItem("City")

    dis.innerHTML = "City removed"
})