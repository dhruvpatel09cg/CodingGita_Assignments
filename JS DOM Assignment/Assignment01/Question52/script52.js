let box = document.getElementById("box")
let btn = document.getElementById("btn")

let colors = [
    "red",
    "blue",
    "green",
    "yellow",
    "orange",
    "purple"
]

btn.addEventListener("click", () => {
    let random = Math.floor(Math.random() * colors.length)

    box.style.backgroundColor = colors[random]
})