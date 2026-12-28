while True:
    name = input("Ismingizni kiriting: ")

    if name.lower() == "stop":
        break

    phone = input("Telefon raqamingizni kiriting: ")

    with open("contacts.txt", "a") as file:
        file.write(name + " " + phone + "\n")

print("Dastur tugadi!")