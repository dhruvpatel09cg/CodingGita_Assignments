let quote = document.getElementById("quote")
let author = document.getElementById("author")
let btn = document.getElementById("btn")

let quotes = [
    {
        quote: "Be the change you wish to see in the world.",
        author: "Mahatma Gandhi"
    },
    {
        quote: "Dream, dream, dream. Dreams transform into thoughts.",
        author: "A. P. J. Abdul Kalam"
    },
    {
        quote: "Arise, awake, and stop not until the goal is reached.",
        author: "Swami Vivekananda"
    },
    {
        quote: "Stay hungry, stay foolish.",
        author: "Steve Jobs"
    },
    {
        quote: "In the middle of difficulty lies opportunity.",
        author: "Albert Einstein"
    }
]

btn.addEventListener("click", () => {
    let random = Math.floor(Math.random() * quotes.length)

    quote.innerHTML = quotes[random].quote
    author.innerHTML = "- " + quotes[random].author
})