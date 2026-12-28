while True:
    text = input("Matn kiriting: ")

    if text.lower() == "stop":
        break

    with open("notes.txt", "a") as file:
        file.write(text + "\n")