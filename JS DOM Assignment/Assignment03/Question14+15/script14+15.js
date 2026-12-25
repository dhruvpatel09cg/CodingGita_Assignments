let dis = document.getElementById("dis")
let btn = document.getElementById("btn")
let inp = document.getElementById("inp")

let favMovies = ["Entertainment", "Tumbad", "Padmavat", "Animal", "96"]

function saveMovies(movies){
    localStorage.setItem("Movies", JSON.stringify(movies))
}
saveMovies(favMovies)

btn.addEventListener("click",showList)

function showList(){
    favMovies.push(inp.value)
    localStorage.setItem("Movies", JSON.stringify(favMovies))
    dis.innerHTML = JSON.parse(localStorage.getItem("Movies"))
}