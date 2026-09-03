class Employee {
    constructor(name,age,skill) {
        this.name = name;
        this.age = age;
        this.skill = skill;
    }
     info() {
        console.log(`${this.name},${this.age},${this.skill}`);
    }
     role() {
        console.log(`Employee role`);
    }
}
    class Developer extends Employee {
         role() {
            console.log(`testing role`);
        }
         work() {
            console.log(`Developer work`);
        }
    }
    class Tester extends Employee {
         role() {
            console.log(`Hello I am a developer`);
        }
         work() {
            console.log(`I am working person`);
        }
    }
        let d  = new Developer("Anantha",22,"Python")
        let t = new Tester("Ram",22,"Ananlyst")
        d.info();
        t.info();
        d.role();
        t.info();
        d.work();
        t.work();
    
