let para = document.getElementById("para")
let btn = document.getElementById("btn")

let isReading = false

btn.addEventListener("click", () => {
    if (isReading == false) {
        document.body.style.backgroundColor = "#FFFDD0"
        para.style.fontSize = "24px"
        btn.innerHTML = "Exit Reading Mode"
        isReading = true
    }
    else {
        document.body.style.backgroundColor = "white"
        para.style.fontSize = "16px"
        btn.innerHTML = "Activate Reading Mode"
        isReading = false
    }
})