class ATM {
    #balance =  50000;
    withdrawAmt(amt) {
        if(this.#balance > amt) {
            this.#balance -= amt;
        } else {
            console.log("Insuffesient Funds");
        }
    }
    check_balance() {
        console.log(`The amount is: ${this.#balance}`);
    }
}
let money = new ATM();
money.withdrawAmt(5000);
money.check_balance();


