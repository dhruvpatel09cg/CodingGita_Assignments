let para = document.getElementById("para")
let btn = document.getElementById("change")
btn.addEventListener("click",txtChange)

function txtChange(){
    para.innerHTML = `<p>Text of this paragraph has been changed after you clicked the button.</p>`
}