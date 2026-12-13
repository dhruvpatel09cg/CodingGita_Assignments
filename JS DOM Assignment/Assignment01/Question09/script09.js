let quotes = [
    {
        quote: "Be the change you want to see in the world",
        author: "Gandhi"
    },
    {
        quote: "Rise wake-up and try till you get your goal",
        author: "Swami Vivekanand"
    },
    {
        quote: "Smile everybody smile, whether we lose whether we win we have to smile",
        author: "Rohit Sharma"
    },
    {
        quote: "Hardwork + Dedication + Determination = Success",
        author: "Bajrang Lal"
    },
    {
        quote: "A good start is half done",
        author: "R L Kumawat"
    },
    {
        quote: "Do your job and pay no worry about returns",
        author: "Lord Krishna"
    },
    {
        quote: "Dream isn't what you see in sleep, dream is something that doesn't let you sleep",
        author: "A P J Abdul Kalam"
    }
]

let qut = document.getElementById("quote")
let auth =  document.getElementById("auth")
let btn = document.getElementById("btn")

btn.addEventListener("click",newQuote)

function newQuote(){
    let ran = Math.floor(Math.random()*quotes.length)

    qut.innerHTML = quotes[ran].quote
    auth.innerHTML = "-"+quotes[ran].author
}