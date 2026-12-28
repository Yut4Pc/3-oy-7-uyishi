products = {}

with open("products.txt", "r") as file:
    for line in file:
        name, price = line.split()
        products[name] = int(price)

print("Jami narx:", sum(products.values()))

print("Eng qimmat:", max(products, key=products.get))
print("Eng arzon:", min(products, key=products.get))