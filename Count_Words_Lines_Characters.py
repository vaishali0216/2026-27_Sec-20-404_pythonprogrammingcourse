file = open("sample.txt", "w")

file.write("Welcome to Python\n")
file.write("File Handling Program")

file.close()

file = open("sample.txt", "r")

content = file.read()

words = content.split()
lines = content.splitlines()
characters = len(content)

print("Number of Words:", len(words))
print("Number of Lines:", len(lines))
print("Number of Characters:", characters)

file.close()