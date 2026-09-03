age = int(input("Enter the Age"))

if age < 18:
    raise ValueError("Age must be 18 or above")

print("Eligible")

# Custom Exception with class
class InsufficientBalanceError(Exception):
    pass

balance = 500
withdraw = 1000

try:
    if withdraw > balance:
        raise InsufficientBalanceError("Insufficient balance")
        
    balance -= withdraw
except InsufficientBalanceError as ie:
    print(ie)
