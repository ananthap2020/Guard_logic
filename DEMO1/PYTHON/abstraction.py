# Abstraction is the process of hiding implementation details and showing only the essential features to the user
# Car, Tv
# Using : ABC (abstract class), abstract methods (ABC - obj cannot be created)
# Why we need to make abstract methods in abstract class?
from abc import ABC, abstractmethod


class Vechile(ABC):

    # methods that as a body (concrete/normal methods)
    # methods that doesnot have a body (abstract methods) - @abstractmethod
    @abstractmethod
    def start(self):
        pass

    def stop(self):
        print("Vechile manually stops")


class Car(Vechile):
    # Override
    def start(self):
        print("Car Automatically starts")

    def stop(self):
        print("Car automatically stops")


# v = Vechile()
# v.start()
# v.stop()
c = Car()
c.start()
c.stop()
