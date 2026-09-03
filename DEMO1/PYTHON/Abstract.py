print(3 + 4)
print("Anantha" + "P")
class Student:
    def __init__(self, marks):
        self.marks = marks
        
    def __add__(self, other):
        return self.marks + other.marks
    
s1 = Student(90)
s2 = Student(80)
s3 = Student(70)
res = s1 + s2 + s3
print(res.marks)

class Person:
    def __init__(self, name,marks):
        self.name = name
        self.age = marks
    def __gt__(self, other):
        return self.marks > other.marks
        
p1 = Person("Ram",30)
p2 = Person("Shyam",25)
if p1 > p2:
    print(f"{p1.name} scores highest marks")
else:
    print(f"{p2.name} scores highest marks")

print(len("Anantha"))
l1 = [1,2,3]
print(len(l1))
d1 = {name,}