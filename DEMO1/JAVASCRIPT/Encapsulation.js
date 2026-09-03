class Bank {
    #balance;
    constructor(balance) {
        this.#balance = balance //public
    }
    getBalance() {
        return this.#balance
    }
    setBalance(newBalance) {
        if(newBalance > 0) {
            this.#balance = newBalance
        }
        else {
            console.log=("Invalid Balance")
        }
    }
}

let b = new Bank(30000)
//console.log(b.#balance) 
console.log(b.getBalance())
b.setBalance(60000)
console.log(b.getBalance())