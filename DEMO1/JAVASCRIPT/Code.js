class Mentor {
    name = "Ayush";
    age = "25";
    skill = "Java";
    teach() {
        console.log("Mentor teaches");
    }
    groom() {
        console.log("Mentor groom");
    }
}
let m = new Mentor();
console.log(m.name);
console.log(m.age);
console.log(m.skill);
m.teach();
m.groom();
let mentor = {
    "fname" : "ayush",
    "age" : "25",
    "skill" : "Java",
    teach() {
        console.log("Mentor teaches");
    },
    groom() {
        console.log("Mentor grroms");
    }
}
console.log(`${mentor.fname} ${mentor.age} ${mentor.skill}`);

