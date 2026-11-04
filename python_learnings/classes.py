class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def greet(self):
        return f"Hello {self.name}, you are {self.age} years old."
p1=Person("Yeswanth",21)
print(p1.greet())

print(p1.name)
p1.age=22
print(p1.age)
print(type(p1))
print(isinstance(p1,Person))