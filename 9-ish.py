filename = input("Fayl nomini kiriting: ")

with open(filename, "rb") as file:
    data = file.read()

size = len(data)

print("Baytlarda:", size)
print("Kilobaytlarda:", size / 1024)