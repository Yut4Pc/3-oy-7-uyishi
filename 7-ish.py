with open("text.txt", "r") as file:
    text = file.read()

word = input("Qidiriladigan so'zni kiriting: ")

count = text.lower().split().count(word.lower())

if count > 0:
    print("So'z", count, "marta qatnashgan")
else:
    print("So'z topilmadi")