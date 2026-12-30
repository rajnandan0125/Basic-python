text = input("Enter some text: ")

with open("message.txt", "w") as file:
    file.write(text)

with open("message.txt", "r") as file:
    content = file.read()

print("File Content:")
print(content)