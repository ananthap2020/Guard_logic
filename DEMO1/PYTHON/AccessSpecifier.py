# accessspecifiers.py

# public, protected(_), private(__)
# public - Everywhere
class Student:
    def __init__(self):
        self.marks = 60 # public
    def display(self):
        print(self.marks)

s = Student()
print(s.marks)
s.display()

# Protected _ (in same class & childclass)
class Student:
    def __init__(self):
        self._marks = 100 # protected

class GraduateStudent(Student):
    def display(self):
        print(self._marks)

gs = GraduateStudent()

print(gs._marks) # Still Accessible (not recommend)
gs.display()


# private __ (inside the class (setter & getter),
class Student:
    def __init__(self):
        self.__marks = 260 # private
    def display(self):
        print(self.__marks)

s = Student()
print(s._Student__marks)
s.display()
