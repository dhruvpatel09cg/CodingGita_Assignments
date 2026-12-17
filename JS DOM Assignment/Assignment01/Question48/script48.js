let para = document.getElementById("para")
let btn = document.getElementById("btn")

let isHighContrast = false

btn.addEventListener("click", () => {
    if (isHighContrast == false) {
        document.body.style.backgroundColor = "black"
        para.style.color = "yellow"

        btn.innerHTML = "Normal View"
        isHighContrast = true
    }
    else {
        document.body.style.backgroundColor = "white"
        para.style.color = "black"

        btn.innerHTML = "High Contrast View"
        isHighContrast = false
    }
})