def add():
    a = 10
    b = 20
    c = a + b
    print(c)
    
add()

def cube():
    a1 = 12
    cube = a1 * a1 * a1
    print(cube)
    
cube()
    
def square():
    s = 12
    square = s * s
    print(s)
        
square()    

def find_largest(num1, num2, num3):
    # Added indentation for the logic block
    if (num1 >= num2) and (num1 >= num3):
        largest = num1
    elif (num2 >= num1) and (num2 >= num3):
        largest = num2
    else:
        largest = num3
        
    return largest  # Returns the result

# Example usage:
result = find_largest(45, 99, 12)
print(f"The largest number is: {result}")