students = {}

with open("students.txt", "r") as file:
    for line in file:
        name, ball = line.split()
        students[name] = int(ball)

print("Eng yuqori ball:", max(students, key=students.get))
print("O'rtacha ball:", sum(students.values()) / len(students))

with open("passed.txt", "w") as passed:
    with open("failed.txt", "w") as failed:

        for name, ball in students.items():
            if ball >= 70:
                passed.write(f"{name} {ball}\n")
            else:
                failed.write(f"{name} {ball}\n")