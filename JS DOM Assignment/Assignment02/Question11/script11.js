let cart = JSON.parse(localStorage.getItem("products")) || []

let id = document.getElementById("id")
let name = document.getElementById("name")
let price = document.getElementById("price")
let qunt = document.getElementById("qunt")

let tab = document.getElementById("tab")
let add = document.getElementById("add")

function displayCart() {

    let oldRows = document.querySelectorAll(".product-row")

    oldRows.forEach(row => {
        row.remove()
    })

    let srn = 0

    cart.forEach(item => {

        srn++

        let tr = document.createElement("tr")
        tr.className = "product-row"

        let td1 = document.createElement("td")
        td1.innerHTML = srn

        let td2 = document.createElement("td")
        td2.innerHTML = item.id

        let td3 = document.createElement("td")
        td3.innerHTML = item.name

        let td4 = document.createElement("td")
        td4.innerHTML = item.price

        let td5 = document.createElement("td")

        let quantity = document.createElement("span")
        quantity.innerHTML = item.qunt

        let inc = document.createElement("button")
        inc.innerHTML = "+"

        inc.addEventListener("click", () => {

            item.qunt++

            localStorage.setItem("products", JSON.stringify(cart))

            displayCart()
        })

        let dec = document.createElement("button")
        dec.innerHTML = "-"

        dec.addEventListener("click", () => {

            if (item.qunt > 1) {
                item.qunt--
            }

            localStorage.setItem("products", JSON.stringify(cart))

            displayCart()
        })

        td5.append(dec, quantity, inc)

        let td6 = document.createElement("td")
        td6.innerHTML = item.price * item.qunt

        let td7 = document.createElement("td")

        let rem = document.createElement("button")
        rem.innerHTML = "Remove Item"

        rem.addEventListener("click", () => {

            cart = cart.filter(product => product.id !== item.id)

            localStorage.setItem("products", JSON.stringify(cart))

            displayCart()
        })

        td7.append(rem)

        tr.append(td1, td2, td3, td4, td5, td6, td7)

        tab.append(tr)
    })

    let grandTotal = 0

    cart.forEach(item => {
        grandTotal += item.price * item.qunt
    })

    let totalRow = document.createElement("tr")
    totalRow.className = "product-row"

    let totalCell = document.createElement("td")
    totalCell.colSpan = 5
    totalCell.innerHTML = "Grand Total"

    let amountCell = document.createElement("td")
    amountCell.innerHTML = grandTotal

    totalRow.append(totalCell, amountCell)

    tab.append(totalRow)
}

add.addEventListener("click", () => {

    let obj = {
        id: id.value,
        name: name.value,
        price: Number(price.value),
        qunt: Number(qunt.value)
    }

    if (id.value === "" || name.value === "" ||
        price.value === "" || qunt.value === "") {

        alert("Please fill all fields")
        return
    }

    if (obj.price <= 0 || obj.qunt <= 0) {
        alert("Price and quantity must be greater than zero")
        return
    }

    let exists = cart.find(item => item.id === obj.id)

    if (exists) {
        exists.qunt += obj.qunt
    }
    else {
        cart.push(obj)
    }

    localStorage.setItem("products", JSON.stringify(cart))

    displayCart()

    id.value = ""
    name.value = ""
    price.value = ""
    qunt.value = ""
})

displayCart()