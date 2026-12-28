products = []

for i in range(5):
    name = input("Mahsulot nomini kiriting: ")
    products.append(name)

with open("products.txt", "w") as file:
    for product in products:
        file.write(product + "\n")

with open("products.txt", "r") as file:
    print(file.read())