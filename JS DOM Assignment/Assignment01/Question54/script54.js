let dis = document.getElementById("dis")
let btn = document.getElementById("btn")

let animals = [
    "Lion",
    "Tiger",
    "Elephant",
    "Giraffe",
    "Monkey",
    "Zebra",
    "Rabbit",
    "Panda"
]

btn.addEventListener("click", () => {
    let random = Math.floor(Math.random() * animals.length)

    dis.innerHTML = "Your animal is: " + animals[random]
})