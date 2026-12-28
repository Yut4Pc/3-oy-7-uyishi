with open("names.txt", "r") as file:
    names = file.readlines()

with open("long_names.txt", "w") as long_file:
    with open("short_names.txt", "w") as short_file:

        for name in names:
            if len(name.strip()) > 5:
                long_file.write(name)
            else:
                short_file.write(name)