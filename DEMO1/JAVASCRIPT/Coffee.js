class Coffee {
    #boil_water() {
        console.log("Boil the water")
    }
    #boil_milk() {
        console.log("Milk added")
    }

    #boil_beans() {
        console.log("Beans added")
    }

coffeeready() {
    this.boil_water();
    this.boil_milk();
    this.boil_beans();
    console.log("Coffee is ready");
}
}
let ca = new coffeeready()
ca.boil_water()