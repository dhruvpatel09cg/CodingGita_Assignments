let dis = document.getElementById("dis")
let inc = document.getElementById("inc")
let dec = document.getElementById("dec")

let count = 0

inc.addEventListener("click", () => {
    count += 10
    dis.innerHTML = count
    if (count > 50) {
        dis.style.color = "green"
    }
    else if (count < 0) {
        dis.style.color = "red"
    }
    else {
        dis.style.color = "black"
    }
})
dec.addEventListener("click", () => {
    count -= 10
    dis.innerHTML = count
    if (count > 50) {
        dis.style.color = "green"
    }
    else if (count < 0) {
        dis.style.color = "red"
    }
    else {
        dis.style.color = "black"
    }
})