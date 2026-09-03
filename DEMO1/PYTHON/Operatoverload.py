# OPERATOR OVERLOADING - dunder methods, magic methods


print(3 + 5)  # 8
print("MD AFFAN" + "ANWAR")



class Student:
    def __init__(self, marks):
        self.marks = marks


    def __add__(self, other):
        return Student(self.marks + other.marks)


    def __sub__(self, other):
        return Student(self.marks - other.marks)


    def __mul__(self, other):
        return Student(self.marks * other.marks)


    def __truediv__(self, other):
        return Student(self.marks / other.marks)


    def __eq__(self, other):
        return self.marks == other.marks


    def __lt__(self, other):
        return self.marks < other.marks


    def __gt__(self, other):
        return self.marks > other.marks



s1 = Student(85)
s2 = Student(90)
s3 = Student(80)


res = s1 + s2 + s3
print(res.marks)


res2 = s1 - s2
print(res2.marks)


res3 = s1 * s2
print(res3.marks)


res4 = s1 / s2
print(res4.marks)


print(s1 == s2)
print(s1 < s2)
print(s1 > s2)