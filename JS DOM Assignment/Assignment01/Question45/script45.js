let dis = document.getElementById("dis")
let btn = document.getElementById("btn")

let count = 15

btn.addEventListener("click", () => {
    if (count > 0) {
        count--
        dis.innerHTML = count
    }
    if (count == 0) {
        dis.innerHTML = "Finished!"
        dis.style.color = "red"
        btn.disabled = true
    }
})