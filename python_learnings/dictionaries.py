student = {"name": "Yeswanth", "age": 21, "course": "Python"}
print(student)

print(student["name"])
print(student.get("age"))

student["age"] = 22
student["city"] = "Bhimavaram"
print(student)

student.pop("course")
print(student)

print(student.keys())
print(student.values())
print(student.items())