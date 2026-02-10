with open("marks.txt", "r") as file:
    lines = file.readlines()
    print
    count = len(lines)

print("Total number of records:", count)