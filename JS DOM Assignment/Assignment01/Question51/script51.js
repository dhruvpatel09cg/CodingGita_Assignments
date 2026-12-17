let quote = document.getElementById("quote")
let btn = document.getElementById("btn")

let quotes = [
    "Believe in yourself.",
    "Dream big and work hard.",
    "Never give up.",
    "Stay hungry, stay foolish.",
    "Success comes with hard work.",
    "Every day is a new beginning."
]

btn.addEventListener("click", () => {
    let random = Math.floor(Math.random() * quotes.length)
    quote.innerHTML = quotes[random]
})