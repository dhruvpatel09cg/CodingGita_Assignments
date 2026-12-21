let inp = document.getElementById("use")
inp.addEventListener("input",()=>{
    localStorage.setItem("user",inp.value)
})

let p = document.getElementById("dis")
p.innerHTML = "Entered username: null"

let btn = document.getElementById("btn")
btn.addEventListener("click",()=>{
    let use = localStorage.getItem("user")
    p.innerHTML = `Entered username: ${use}`
    if (use==""){
        p.innerHTML = "Entered username: null"
    }
})