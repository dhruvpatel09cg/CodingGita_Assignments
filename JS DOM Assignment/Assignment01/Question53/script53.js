let dis = document.getElementById("dis")
let btn = document.getElementById("btn")

let cities = [
    "Mumbai",
    "Delhi",
    "Jaipur",
    "Goa",
    "Manali",
    "Bangalore"
]

btn.addEventListener("click", () => {
    let random = Math.floor(Math.random() * cities.length)

    dis.innerHTML = "Your next destination: " + cities[random]
})