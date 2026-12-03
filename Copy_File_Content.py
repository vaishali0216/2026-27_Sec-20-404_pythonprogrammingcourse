# Create source file
file = open("source.txt", "w")
file.write("Welcome to Python Programming")
file.close()

# Open source file
source = open("source.txt", "r")

# Read source content
content = source.read()
source.close()

# Open destination file
destination = open("destination.txt", "w")

# Write content into destination file
destination.write(content)
destination.close()

print("File content copied successfully")

# Display destination content
file = open("destination.txt", "r")
print("Destination File Content:")
print(file.read())
file.close()