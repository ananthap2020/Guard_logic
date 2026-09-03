class Animal {
     make_sound() {
        console.log("Animals make sound");
    }
}   
class Dog extends Animal {
     make_sound() {
        console.log("Bow Bow");
    }
}
class Cat extends Animal {
    make_sound() {
        console.log("Meow Meow");
    }
}

let a = new Animal();
let d = new Dog();
let c = new Cat();
a.make_sound();
d.make_sound();
c.make_sound();
