let save = document.getElementById("save")
let rem = document.getElementById("remove")
let dis = document.getElementById("dis")

save.addEventListener("click",()=>{
    localStorage.setItem("name","Janvi")
    localStorage.setItem("hobby","Jamming")
    localStorage.setItem("country","Turkey")

    dis.innerHTML = "Data saved successfully"
})

rem.addEventListener("click",()=>{
    localStorage.removeItem("hobby")
    dis.innerHTML = "Hobby removed"
})