// function declaration
function findMaximum(param1, param2, param3) {
    if (param1 >= param2 && param1 >= param3) {
        return param1;
    } else if (param2 >= param1 && param2 >= param3) {
        return param2;
    } else {
        return param3;
    }
}

console.log(findMaximum(20, 10, 30)); // Now correctly outputs: 30

//function expression

const functionExpression = function(pa1,pa2,pa3){
    if(pa1 >= pa2 && pa1 >= pa3)
        {
            return pa1;
}
    else if(pa2>= pa1 && pa2 >= pa3) {
        return pa2;
    }
    else {
        return pa3;
    }
    }
console.log(functionExpression(1,2,3)); 

//function expression with arrow function
const functionExpressionArrow = (p1,p2,p3) => {
    if(p1 >= p2 && p1 >= p3) {
        return p1;
    } else if(p2 >= p1 && p2 >= p3) {
        return p2;
    } else {
        return p3;
    }
}
console.log(functionExpressionArrow(8,4,9));

//function overloading 
function add(a,b){
    console.log(a+b);
}
function add2(c,d,e){
    return (c+d+e);
}
add(5, 10);
add2(5, 10, 15);