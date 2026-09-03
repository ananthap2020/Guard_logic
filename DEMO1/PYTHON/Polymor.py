class Animal:
    def sound(self):
        print("Animal makes a sound")
        
class dog(Animal):
    def sound(self):
        super().sound()
        print("Dog makes sound like bow bow")
        
d = dog()
d.sound()

class Test:
    def add(self, a, b):
        return a + b
    def add(self, a, b, c):
        return a + b + c

    def add(self, *numbers):
        return sum(numbers)
    
t = Test()
print(t.add(10, 20))
print(t.add(10, 20, 30))
print(t.add(0))
print(t.add(10))

class Dog:
    def swim(self):
        print("Dog swims")
        

class Duck:
    def swim(self):
        print("Duck swims")

def make_swim(obj):
    obj.swim()
    
d = Dog()
dc = Duck()

make_swim(d)
make_swim(dc)

class Parrot:
    def fly(self):
        print("Parrot flies")
        
class Airplane:
    def fly(self):
        print("Airplane flies")
        
def makke_it_fly(thing):
    thing.fly()
    
parrot = Parrot()
airplane = Airplane()  

makke_it_fly(parrot)
makke_it_fly(airplane)
    