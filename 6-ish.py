try:
    with open("text.txt", "r") as file:
        text = file.read()

    with open("copy.txt", "w") as file:
        file.write(text)

    print("Nusxalash muvaffaqiyatli!")

except FileNotFoundError:
    print("Fayl topilmadi!")