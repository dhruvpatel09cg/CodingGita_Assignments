let para = document.getElementById("para")
let btn = document.getElementById("btn")

let isWarm = true

btn.addEventListener("click", () => {
    if (isWarm == true) {
        document.body.style.backgroundColor = "#D6EAF8"
        para.style.color = "#21618C"
        btn.style.backgroundColor = "#3498DB"
        btn.style.color = "white"

        btn.innerHTML = "Warm Theme"
        isWarm = false
    }
    else {
        document.body.style.backgroundColor = "#FDEBD0"
        para.style.color = "#BA4A00"
        btn.style.backgroundColor = "#E67E22"
        btn.style.color = "white"

        btn.innerHTML = "Cool Theme"
        isWarm = true
    }
})