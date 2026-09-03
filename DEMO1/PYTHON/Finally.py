# try - except - else - finally
try:
    a = 10
    b = 2
    result = a / b
except ZeroDivisionError:
    print("Cannot divide by Zero")
else:
    print("Result: ", result)

# finally
finally:
    print("Execution Completed")
