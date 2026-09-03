var a = 20;
var a = 10;
a = 30;
console.log(a);

let b = 30;
console.log(b);


function test() {
    var c = 40;
    console.log(c);
}
test();
console.log(c); // This will throw an error because c is not defined in this scope


 let d = 50;
 console.log(d);
 let d = 60; // This will throw an error because d has already been declared in the same scope
 d = 70; // This is valid because we are reassigning the value of d, not redeclaring it
 console.log(d);


 if (true) {
    let e = 80;
    console.log(e);
 } 
 console.log(e); // This will throw an error because e is not defined in this scope
