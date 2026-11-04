print("--- 1. Single Inheritance ---")
class Parent:
    def func1(self):
        return "Parent function"

class Child(Parent):
    def func2(self):
        return "Child function"

c1 = Child()
print(c1.func1())
print(c1.func2())


print("\n--- 2. Multilevel Inheritance ---")
class Grandfather:
    def func_grandpa(self):
        return "Grandfather function"

class Father(Grandfather):
    def func_father(self):
        return "Father function"

class Son(Father):
    def func_son(self):
        return "Son function"

s1 = Son()
print(s1.func_grandpa())
print(s1.func_father())
print(s1.func_son())


print("\n--- 3. Hierarchical Inheritance ---")
class Vehicle:
    def info(self):
        return "This is a vehicle"

class Car(Vehicle):
    def car_info(self):
        return "This is a car"

class Bike(Vehicle):
    def bike_info(self):
        return "This is a bike"

car = Car()
bike = Bike()
print(car.info())
print(car.car_info())
print(bike.info())
print(bike.bike_info())


print("\n--- 4. Multiple Inheritance ---")
class Engine:
    def start_engine(self):
        return "Engine started"

class MusicSystem:
    def play_music(self):
        return "Playing music"

class SmartCar(Engine, MusicSystem):
    def drive(self):
        return "SmartCar is driving"

sc = SmartCar()
print(sc.start_engine())
print(sc.play_music())
print(sc.drive())


print("\n--- 5. Method Resolution Order (MRO) & Hybrid Inheritance ---")
class A:
    def process(self):
        return "Process from A"

class B(A):
    def process(self):
        return "Process from B"

class C(A):
    def process(self):
        return "Process from C"

class D(B, C):
    pass

d = D()
print(d.process())
print(D.__mro__)