let stu = {
    "name": "John",
    "age": 30,
    "city": "New York"
}
for(let s in stu) {
    console.log(`${s} is ${stu[s]}`);
}

let stu1 = {
    "name": "John",
    "age": 30,
    "city": "New York"
}
for(let s of stu1) {
    console.log(`${s} is ${stu1[s]}`);
}