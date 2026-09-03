# # Default Exception Handler
# print("Program Started")
# a = 10
# print(a / 0) # Exception
# print("Program Ended")


# User Defined Exception Handler

print("Program Started")
try:
    a = 10
    print(a / 0) # Exception
except Exception as e:
    print("Error:", e)

print("Program Ended")
