try:
    result = 10 / 0
except ZeroDivisionError:
    print("Caught ZeroDivisionError")

try:
    num = int("abc")
except (ValueError, TypeError):
    print("Caught ValueError or TypeError")

try:
    x = 10 / 2
except ZeroDivisionError:
    print("Error")
else:
    print("No error occurred, result is:", x)

try:
    f = open("non_existent.txt", "r")
except FileNotFoundError:
    print("File not found caught")
finally:
    print("This always executes regardless of exception")

try:
    age = -5
    if age < 0:
        raise ValueError("Age cannot be negative")
except ValueError as e:
    print("Caught custom raise:", e)

class CustomError(Exception):
    pass

try:
    raise CustomError("This is a custom exception")
except CustomError as e:
    print("Caught custom exception:", e)