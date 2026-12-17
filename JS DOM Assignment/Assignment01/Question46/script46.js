let btn = document.getElementById("btn")
let colors = [
    {name: "Beige", color: "#F5F5DC"},
    {name: "Mint", color: "#D1F2E1"},
    {name: "Lavender", color: "#E6E6FA"}
]

let count = 0

btn.addEventListener("click", ()=>{
    count++
    if (count == 3) {
        count = 0
    }
    document.body.style.backgroundColor = colors[count].color
    btn.innerHTML = colors[count].name
})