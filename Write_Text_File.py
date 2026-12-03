file = open("sample.txt", "w")

text = input("Enter text to write: ")

file.write(text)

file.close()

print("Data written successfully")