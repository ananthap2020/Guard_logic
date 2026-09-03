#if
age = 10
if age >= 18:
    print("Eligible to vote")
    
print("Thank you")

#elif
if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible to vote")
print("Thank you")


#elif ladder
marks = 40
if marks >= 90:
    print("Grade A")
elif marks >= 70:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
elif marks >= 35:
    print("Grade D")
else:
    print("fail")
    
    
#nested if
free_tonight = True
friends_available = False
if free_tonight:
    if friends_available:
        print("Go out for party")
    else:
        print("Order food online")
else:
    print("Continue with work")
    
    
#match
day = 4
match day:
    case 1: print("Mon")
    case 2: print("Tue")
    case 3: print("Wed")
    case 4: print("Thur")
    case 5: print("Fri")
    case _: print("Invalid day")
    

#case 3,4,5 - summer, 6,7,8 - rainy, 9,10,11,12
month = 18
match month:
    case 3|4|5:
        print("Summer")
    case 6|7|8:
        print("Winter")
    case 9|10|11|12:
        print("Rainy")
    case 1|2:
        print("Autumn")
    case _:
        print("Invalid month")
        
#looping 
for i in range(6):
    print(i)
#first 5 numbers
for i in range(5):
    print(i)
#even numbers (2 4 6 8 10)
for num in range(1,11):
    if num%2 == 0:
        print(num)
        
#while 
i = 0
while i <= 4:
    print(i)
    i += 1

#jumping statements
for i in range(1,6):
    if i == 4:
        break
    print(i)

#continue
# break
for i in range(1,6):
    if i == 4:
        continue
    print(i)

#pass
for i in range(1, 10):
    pass
def add():
    pass

#return 
def square(n):
    return n * n
print(square(3)) #9
