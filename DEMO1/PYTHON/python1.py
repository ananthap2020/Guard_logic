name  = "Anantha"
b = "P"
print(name + b)
print(f"My name is {name} {b} ")

# //String slicing//
str = "Python"
print(str,len(str))
print(str[4])
print(str[-1])
print(id(str)) # Id of memory location of str

# //String slicing//
str = "Python"
print(str[0:3]) # Output: Pyt
print(str[2:])  # Output: thon
print(str[:4])  # Output: Pyth
print(str[1:5:-1])  # Output: ythP