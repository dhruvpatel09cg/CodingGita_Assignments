let dis = document.getElementById("dis")

let skills = ["Public Speaking", "Decision Making", "Stress Management", "Critical Thinking", "Time Management"]
let learnedSkills = JSON.parse(localStorage.getItem("learned"))||[]

function dispSkills(skillsArr){
    dis.innerHTML = ""
    for (let i in skillsArr){
        let li = document.createElement("li")
        let learn = document.createElement("button")
        li.innerHTML = skillsArr[i]
        learn.innerHTML = "Mark as Learned"

        if (learnedSkills.includes(skillsArr[i])){
            learn.disabled = true
            li.style.color = "green"
        }

        learn.addEventListener("click",()=>{
            learnedSkills.push(skillsArr[i])
            learn.disabled = true
            li.style.color = "green"
            localStorage.setItem("learned",JSON.stringify(learnedSkills))
        })
        dis.append(li)
        li.append(learn)
    }
}
dispSkills(skills)