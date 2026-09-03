var a = 10;
function outer() {
    var b = 20;
    function inner() {
        if(true) {
            var c = 30;
            console.log(a); // 10
            console.log(b); // 20
            console.log(c); // 30
        }
    }
    inner();
}
outer();