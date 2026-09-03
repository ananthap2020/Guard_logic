# def add():
#     a= 10; b = 20
#     print(a+b)
# add()
    
# def add2(a1, b1):
#     print(a1 + b1)
# add2(100, 200)
    
    
# def add3():
#     a2 = 10; b2 = 40
#     return a2 + b2
# res = add3()
# print(res)


# def add5(a3, b3):
#     c = a3 + b3
#     return c
# print(add5(30, 30))   

# def square():
#     d = 5
#     print(d * d)
# square()

# def square2(d1):
#     print(d1 * d1)
# square2(3) 

# def square4():
#     c1 = 4
#     return c1 * c1
# res1 = square4()
# print(res1)

# def square5(v1):
#     b2 = v1 * v1
#     return b2
# print(square5(9))

def add(*numbers):
    return sum(numbers)
print(add(10,20))
print(add(10,20,30))
print(add(10,20,30,40))