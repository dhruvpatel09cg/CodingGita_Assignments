let btn = document.getElementById("btn")
let dis = document.getElementById("dis")

localStorage.setItem("name","Anya")
localStorage.setItem("Hobby","Running")

btn.addEventListener("click",()=>{
    localStorage.clear()

    dis.innerHTML = "Local storage is clear."
})