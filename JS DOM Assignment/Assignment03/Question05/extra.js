localStorage.setItem("name", "Freya")
localStorage.setItem("hobby","Sports")
localStorage.setItem("country", "India")

let a = document.createElement("h3")
document.body.append(a)
a.innerHTML = `Name: ${localStorage.getItem("name")}`

let b = document.createElement("h3")
document.body.append(b)
b.innerHTML = `Hobby: ${localStorage.getItem("hobby")}`

let c = document.createElement("h3")
document.body.append(c)
c.innerHTML = `Country: ${localStorage.getItem("country")}`