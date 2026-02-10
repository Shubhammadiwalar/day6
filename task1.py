name = input("Enter your name: ")
goal = input("Enter your Daily Goal: ")

with open("journal.txt", "a") as file:
    file.write(name + " - " + goal + "\n")

    print("saved successfully!")