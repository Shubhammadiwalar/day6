import csv
with open("C:\\Users\\shubh\\OneDrive\\Desktop\\intern\\week 2\\day 1\\Company_Data.csv",mode="r") as file:
    csv_reader = csv.reader(file)
    for lines in csv_reader:
        print(lines)