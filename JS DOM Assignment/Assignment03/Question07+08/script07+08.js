let btn = document.getElementById("btn")
let h2 = document.getElementById("h2")
let notify = JSON.parse(localStorage.getItem("notificationsEnabled"))??true
// btn.addEventListener("click",()=>{
//     if (notify){
//         localStorage.setItem("notificationsEnabled",notify)
//         notify = false
//     }else{
//         localStorage.setItem("notificationsEnabled",notify)
//         notify = true
//     }
// })

btn.addEventListener("click",()=>{
    notify = !notify
    localStorage.setItem("notificationsEnabled",notify)
})

if (notify){
    h2.innerHTML = "Notifications On"
}else{
    h2.innerHTML = "Notifications Off"
}