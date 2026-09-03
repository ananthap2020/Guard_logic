# attr - Private(_ ), access (getters and setters) , public , protected(_)
class Bank:
    def __init__(self):
        self.__balance = 25000 # private variable
        
    # getter
    def get_balance(self):
        print(f"The balance is {self.__balance}")
        
    #setter
    def set_balance(self, new_balance):
        if new_balance < 0:
            print("No balance")
        else:
            self.__balance = new_balance

b = Bank()
# print(b.__balance) # not directly accessed (getter and setter)
# Name Mangling (objref._classname__attr)
print(b._Bank__balance)
b.get_balance()
b.set_balance(100000)
b.get_balance()
