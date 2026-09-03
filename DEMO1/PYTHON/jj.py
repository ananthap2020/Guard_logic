# Abstraction is the process of hiding implementation details and showing only the essential features to the user.
# Car, Tv
# Using : ABC (abstract class) , abstract methods (ABC - obj cannot be created)
# Why we need to make abstract methods in abstract class?
from abc import ABC, abstractmethod
class Vechile(ABC):
    # methods that as a body (concrete/normal methods)
    # methods that doesnot have a body (abstract methods) - @abstractmethod
    # 50% abstractions, 100% Abstraction (all the methods in the ABC should be abstract methods)
    @abstractmethod
    def start(self):
        pass
    @abstractmethod    
    def stop(self):
        pass
        
class Car(Vechile, ABC):
    pass


class Autocar(Car):
    def start(self):
        print("Auto Car starts")
        
    def stop(self):
        print("Auto Car stops")
   
# v = Vechile()
# v.start()
# v.stop()
# c = Car()


ac = Autocar()
ac.start()
ac.stop()