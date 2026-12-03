# Create a file
file = open("sample.txt", "w")
file.write("Python is easy. Python is powerful.")
file.close()

# Read file contents
file = open("sample.txt", "r")
content = file.read()
file.close()

# Get search and replace words
old_word = input("Enter word to search: ")
new_word = input("Enter new word: ")

# Replace the word
content = content.replace(old_word, new_word)

# Write updated content
file = open("sample.txt", "w")
file.write(content)
file.close()

print("Word replaced successfully")

# Display updated content
file = open("sample.txt", "r")
print("Updated File Content:")
print(file.read())
file.close()