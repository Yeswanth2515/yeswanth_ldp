print("--- 1. Method Overriding (Runtime Polymorphism) ---")
class Dog:
    def make_sound(self):
        return "Bark"

class Cat:
    def make_sound(self):
        return "Meow"

def animal_sound(animal_object):
    print(animal_object.make_sound())

d = Dog()
c = Cat()
animal_sound(d)
animal_sound(c)


print("\n--- 2. Duck Typing ---")
class Duck:
    def fly(self):
        return "Duck is flying"

class Airplane:
    def fly(self):
        return "Airplane is flying"

def let_it_fly(entity):
    print(entity.fly())

let_it_fly(Duck())
let_it_fly(Airplane())


print("\n--- 3. Operator Overloading ---")
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

    def __str__(self):
        return f"Point({self.x}, {self.y})"

p1 = Point(1, 2)
p2 = Point(3, 4)
p3 = p1 + p2
print(p3)


print("\n--- 4. Built-in Function Polymorphism ---")
print(len("Hello"))
print(len([1, 2, 3, 4]))
print(len({"a": 1, "b": 2}))