class NotEligibleError(Exception):
    pass
try:
    attendance = float(input("ENter your attendance percentage: "))
    if attendance < 75:
        raise NotEligibleError("You are not eligible for the exam due to low attendance.")
    print("You are eligible for the exam.")
except NotEligibleError as e:
    print(e)