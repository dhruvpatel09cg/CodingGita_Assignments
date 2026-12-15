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
    },
    {
        quote: "Dream, dream, dream. Dreams transform into thoughts and thoughts result in action.",
        author: "Dr. A.P.J. Abdul Kalam"
    },
    {
        quote: "Life is all about a card game. Choosing the right cards is not in our hand, but playing well with the cards in hand is.",
        author: "Bal Gangadhar Tilak"
    },
    {
        quote: "Take risks in your life. If you win, you can lead. If you lose, you can guide.",
        author: "Swami Vivekananda"
    },
    {
        quote: "Excellence happens not by accident. It is a process.",
        author: "Dr. A.P.J. Abdul Kalam"
    },
    {
        quote: "A nation's culture resides in the hearts and in the soul of its people.",
        author: "Mahatma Gandhi"
    },
    {
        quote: "Swaraj is my birthright and I shall have it.",
        author: "Bal Gangadhar Tilak"
    },
    {
        quote: "Where the mind is without fear and the head is held high.",
        author: "Rabindranath Tagore"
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