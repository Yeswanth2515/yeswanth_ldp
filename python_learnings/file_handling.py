file_name="test.txt"
f=open(file_name,"w")
f.write("Hello, World!\nPython file handling.")
f.close()
print("File written successfully.")

print("\nReading the file content:")
f=open(file_name,"r")
print(f.read())
f.close()

print("\nReading file line by line:")
f=open(file_name,"r")
for line in f:
    print(line.strip())
    print("Line length:", len(line.strip()))
f.close()

print("\nAppending to the file:")
f=open(file_name,"a")
f.write("\nAppending a new line.")
f.close()

print("\nReading the updated file content:")
f=open(file_name,"r")
print(f.read())
f.close()

print("\nChecking out r+ mode:")
f=open(file_name,"r+")
f.write("Writing to the file in r+ mode.")
f.close()

print("\nReadline() method:")
f=open(file_name,"r")
print(f.readline())
f.close()

print("\nReadlines() method:")
f=open(file_name,"r")
print(f.readlines())
f.close()

# print("\nWritelines() method:")
# f=open(file_name,"w")
# lines = ["Line 1\n", "Line 2\n", "Line 3\n"]
# f.writelines(lines) 
# f.close()

print("\nReading the file after writelines():")
f=open(file_name,"r")
print(f.read())
f.close()

print("\nSeek and tell methods:")
f=open(file_name,"r")
f.seek(7)  # Move to the 7th character
print("Current position:", f.tell())
print("Character at current position:", f.read(5)) # Read 5 characters from current position
f.close()

f=open(file_name,"r")
print(f.read())
f.close()
