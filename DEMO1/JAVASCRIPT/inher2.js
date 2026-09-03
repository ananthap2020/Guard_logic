// Parent Class

class Employee {

    constructor(name, age, skill) {

        this.name = name;

        this.age = age;

        this.skill = skill;

    }



    // Common method (Inherited)

    info() {

        console.log("Employee Details");

        console.log("----------------");

        console.log("Name  :", this.name);

        console.log("Age   :", this.age);

        console.log("Skill :", this.skill);

    }



    // Method to be overridden

    role() {

        console.log("Employee Role");

    }

}



// Child Class - Developer

class Developer extends Employee {



    // Method Overriding

    role() {

        console.log("Role : Developer");

    }



    // Child-specific method

    work() {

        console.log("Working on Developing a Project");

    }

}



// Child Class - Tester

class Tester extends Employee {



    // Method Overriding

    role() {

        console.log("Role : Tester");

    }



    // Child-specific method

    work() {

        console.log("Working on Testing a Project");

    }

}



// Creating Objects

let d = new Developer("Rahul", 25, "JavaScript");

let t = new Tester("Priya", 24, "Manual Testing");



// Developer Methods

console.log("===== Developer =====");

d.info();      // Inherited

d.role();      // Overridden

d.work();      // Child Method



console.log();



// Tester Methods

console.log("===== Tester =====");

t.info();      // Inherited

t.role();      // Overridden

t.work();      // Child Method


// 1. Single Inheritance



// One child class inherits from one parent class.



class Animal {

    eat() {

        console.log("Eating...");

    }

}



class Dog1 extends Animal {

    bark() {

        console.log("Barking...");

    }

}



const dog = new Dog1();



dog.eat();

dog.bark();



// Diagram

// Animal

//    │

//    ▼

//   Dog





// 2. Multilevel Inheritance



// A class inherits from a class that already inherits from another class.



class Animal1 {

    eat() {

        console.log("Eating...");

    }

}



class Mammal extends Animal1 {

    walk() {

        console.log("Walking...");

    }

}



class Dog2 extends Mammal {

    bark() {

        console.log("Barking...");

    }

}



const dog = new Dog2();



dog.eat();

dog.walk();

dog.bark();





// Diagram

// Animal

//    │

//    ▼

// Mammal

//    │

//    ▼

//   Dog





// 3. Hierarchical Inheritance



// Multiple child classes inherit from the same parent class.



class Animal2 {

    eat() {

        console.log("Eating...");

    }

}



class Dog3 extends Animal2 {

    bark() {

        console.log("Barking...");

    }

}



class Cat1 extends Animal2 {

    meow() {

        console.log("Meowing...");

    }

}



const dog = new Dog();

const cat = new Cat1();



dog.eat();

cat.eat();





// Diagram

//         Animal

//         /    \

//        ▼      ▼

//      Dog     Cat





// 4. Multiple Inheritance (Using Mixins)



// JavaScript classes do not support multiple inheritance directly. Instead, we use mixins.



const FlyMixin = {

    fly() {

        console.log("Flying...");

    }

};



const SwimMixin = {

    swim() {

        console.log("Swimming...");

    }

};



class Duck {}



Object.assign(Duck.prototype, FlyMixin, SwimMixin);



const duck = new Duck();



duck.fly();

duck.swim();





// Diagram

//  FlyMixin      SwimMixin

//       \          /

//        \        /

//         ▼      ▼

//           Duck



// How Object.assign() Works



// Object.assign(Duck.prototype, FlyMixin, SwimMixin);



// Step 1:



// Duck.prototype = {}



// Step 2: Copy methods from FlyMixin



// Duck.prototype = {

//     fly() {

//         console.log("Flying...");

//     }

// }



// Step 3: Copy methods from SwimMixin



// Duck.prototype = {

//     fly() {

//         console.log("Flying...");

//     },

//     swim() {

//         console.log("Swimming...");

//     }

// }



// Now every Duck object can access both methods.



// 5. Hybrid Inheritance



// Combination of two or more inheritance types.



// Example: Hierarchical + Multilevel



class Animal3 {

    eat() {

        console.log("Eating...");

    }

}



class Mammal extends Animal3 {}



class Dog4 extends Mammal {

    bark() {

        console.log("Barking...");

    }

}



class Cat extends Mammal {

    meow() {

        console.log("Meowing...");

    }

}





// Diagram

//           Animal

//              │

//              ▼

//           Mammal

//           /    \

//          ▼      ▼

//        Dog     Cat