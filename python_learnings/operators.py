a = 10
b = 3

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus (Remainder):", a % b)
print("Exponentiation:", a ** b)

print("Equal to:", a == b)
print("Not equal to:", a != b)
print("Greater than:", a > b)

x = True
y = False
print("Logical AND:", x and y)
print("Logical OR:", x or y)
print("Logical NOT:", not x)

#Membership Operators
numbers = [10, 20, 30]
print(20 in numbers)      
print(50 not in numbers) 

#Identity Operators
a = [1, 2]
b = a
c = [1, 2]
print(a == c)  # True: equal values
print(a is c)  # False: different objects
print(a is b)  # True: same object