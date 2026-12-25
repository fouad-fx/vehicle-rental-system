from abc import ABC, abstractmethod

class Vehicle(ABC):                      # abstraction
    def __init__(self, name, price):
        self.name = name
        self.__price = price             # encapsulation

    @property
    def price(self):
        return self.__price

    @abstractmethod
    def cost(self, days):
        pass

class Car(Vehicle):                      # inheritance
    def cost(self, days):
        return self.price * days

class Motorbike(Vehicle):
    def cost(self, days):                # polymorphism
        total = self.price * days
        return total * 0.9 if days >= 3 else total

for v in [Car("Dacia Logan", 300), Motorbike("Yamaha", 150)]:
    print(v.name, v.cost(3), "DH")