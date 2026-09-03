let studentinfo = [101,"Anantha",8.9,true];
console.log(studentinfo[1]);

//array constructor
let color = new Array("red","green","blue");
console.log(color[2]);

//removing element 
studentinfo.pop(); // removes the last element
console.log(studentinfo);

//removing first element
studentinfo.shift();
console.log(studentinfo);

//adding element at the end
studentinfo.push("JavaScript");
console.log(studentinfo);

//adding element at the beginning
studentinfo.unshift(100);
console.log(studentinfo);

//finding index of an element
let index = studentinfo.indexOf(8.9);
console.log(index);

//splicing an array
let num = [1,2,3,4,5];
num.splice(1,2); //removes 2 elements starting from index 1
console.log(num);

//slicing an array
let slicedArray = num.slice(1,3); //creates a new array from index 1 to 2
console.log(slicedArray);

let num2 = [2,3,4,5,6,7,8,9];
num2.splice(2,3,10,11);
console.log(num2); //removes 3 elements starting from index 2 and adds 10 and 11 at index 2

let fruits = ["apple","banana","cherry"];
console.log(fruits.indexOf("banana")); // returns 1 if no element is found it returns -1
console.log(fruits.includes("banana")); // returns true if element is found else false
console.log(fruits.includes("apple")); 

//checks and puts the elements in ascending order and returns the sorted array 
let a1 = [2,5,3,1,5];
console.log(a1.sort());
console.log(a1.reverse());

//slice 
let a2 = [1,2,3,4,5];
let sliced = a2.slice(1,4); //creates a new array from index 1 to 3
console.log(sliced);

//foreach loop
let even = [1,2,3,4,5];
even.forEach((e) => console.log(e * e)); //prints the square of each element
even.forEach((e) => console.log(e)); //prints each element
