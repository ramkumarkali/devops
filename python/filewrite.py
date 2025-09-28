filename = "example.txt"
with open(filename, 'w') as file:
    file.write("Hello, World!")
    file.write("This is a test.")
    file.write("Goodbye!")
print("File written successfully.")