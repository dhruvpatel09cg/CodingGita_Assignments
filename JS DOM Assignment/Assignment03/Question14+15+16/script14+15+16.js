let dis = document.getElementById("dis")
let btn = document.getElementById("btn")
let inp = document.getElementById("inp")

let favMovies = JSON.parse(localStorage.getItem("Movies"))||["Entertainment", "Tumbad", "Padmavat", "Animal", "96"]

function saveMovies(movies){
    localStorage.setItem("Movies", JSON.stringify(movies))
}

function dispMovies(){
    dis.innerHTML = ""

    for (let i=0; i<favMovies.length; i++){
        let li = document.createElement("li")
        li.className = "film"
        li.innerHTML = favMovies[i]
        let del = document.createElement("button")
        del.innerHTML = "Delete"
        del.addEventListener("click",()=>{
            favMovies.splice(i,1)
            saveMovies(favMovies)
            dispMovies()
        })
        dis.append(li)
        li.append(del)
    }
}

saveMovies(favMovies)
dispMovies()

btn.addEventListener("click",showList)

function showList(){
    if (inp.value.trim()==""){
        return
    }
    favMovies.push(inp.value)
    inp.value = ""
    saveMovies(favMovies)
    dispMovies()
}