//declaring function
//function declaration
function square1() {
    let num = 10;
    console.log(`The square of ${num} is ${num * num}`);
}
square1();

//function expression
let square2 = function() {
    let num = 20;
    console.log(`The square of ${num} is ${num * num}`);
}
square2();
//arrow function shorter syntax =>
let square3 = (num2) =>  console.log(`The square of ${num2} is ${num2 * num2}`);
square3(30);

let add = (a, b) => {console.log(a+b)};
add(10, 20);

//anonymous function
(function() {
    console.log("Hello everybody");
})();
