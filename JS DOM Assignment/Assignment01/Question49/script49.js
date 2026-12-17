let btn = document.getElementById("btn")

let isFocus = false

btn.addEventListener("click", () => {
    if (isFocus == false) {
        document.body.style.backgroundColor = "#D3D3D3"
        heading.style.fontSize = "50px"

        btn.innerHTML = "Remove Focus"
        isFocus = true
    }
    else {
        document.body.style.backgroundColor = "white"
        heading.style.fontSize = "32px"

        btn.innerHTML = "Focus Mode"
        isFocus = false
    }
})