let inp = document.getElementById("inp")
let dis = document.getElementById("dis")
let btn = document.getElementById("btn")
btn.addEventListener("click",()=>{
    saveCity(inp.value)
    dis.innerHTML = getCity()
})
function saveCity(city){
    localStorage.setItem("city",city)
}
function getCity(){
    return localStorage.getItem("city") || "Not Found"
}
saveCity()
getCity()