def greet(name):
    return f"Hello, {name}!"

print(greet("Yeswanth"))

def add(a, b=5):
    return a + b

print(add(10))
print(add(10, 20))

def get_user_info():
    return "Yeswanth", 21, "Python"

name, age, course = get_user_info()
print(name)
print(age)
print(course)



def total(*args):
    return sum(args)
print(total(10, 20, 30))



def show_details(**kwargs):
    print(kwargs)
show_details(name="Ravi", age=22)