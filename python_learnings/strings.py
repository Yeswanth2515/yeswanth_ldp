text = "  Hello, Python World!  "
print(text)

print(text.strip())
print(text.upper())
print(text.lower())
print(text.replace("Python", "Coding"))

sentence = "Python is awesome"
print(sentence.split())

print(sentence[0:6])
print(sentence[-7:])
print(sentence.find("awesome"))
print(sentence.count("o"))
print(sentence.startswith("Python"))
print(sentence.endswith("awesome")) 
print(sentence[::-1])
print(sentence.isalpha())
print(sentence.isdigit())
print(sentence.isalnum())
print(sentence.title())
print(sentence.capitalize())
print(sentence.swapcase())
print(sentence.center(30))
print(sentence.ljust(30))
print(sentence.rjust(30))
print(sentence.zfill(30))
#join method
a=["Python", "is", "fun"]
print("@".join(a))

name = "Yeswanth"
age = 21
print(f"My name is {name} and I am {age} years old.")