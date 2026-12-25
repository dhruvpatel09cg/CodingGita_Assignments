let name = document.getElementById("name")
let hobby = document.getElementById("hob")
let country = document.getElementById("cou")
let btn = document.getElementById("btn")

btn.addEventListener("click",()=>{
    let obj = {
        name : name.value,
        hobby : hobby.value,
        country : country.value
    }
    document.querySelectorAll("h3").forEach((h3) => {
        h3.remove()
    })
    for (let i in obj) {
        localStorage.setItem(i, obj[i])

        let h3 = document.createElement("h3")
        h3.innerHTML = `${i} : ${obj[i]}`
        document.body.append(h3)
    }
})