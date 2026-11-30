file = open("./file_handling/geek.txt", "r")
content = file.read()
print(content)
file.close()


f = open("./file_handling/geek.txt", "r")
print("Filename:", f.name)
print("Mode:", f.mode)
print("Is Closed?", f.closed)

f.close()
print("Is Closed?", f.closed)
