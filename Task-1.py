import csv
import json

names=["Arun", "Priya", "Rahul", "Divya", "Karthik"]

with open("names.txt","w")as file:
   for name in names:
      file.write(name + "\n")
      

print("file write\n")

file.close()
print("start to read")
with open("names.txt", "r")as file:
   data = file.read()

print(data)
file.close()

# -----------------------------------------------------------------


with open("students.csv", "w", newline="") as file:
 writer = csv.writer(file)
 writer.writerow(["Name", "marks"])
 writer.writerow(["Arun", 40])
 writer.writerow(["Priya", 40])
 writer.writerow(["Rahul", 72])
 writer.writerow(["Divya", 88])
 writer.writerow(["karthik", 40])


with open("students.csv", "r") as file:
    reader = csv.DictReader(file)
    print("Students created and filter how scored above 60\n")
    for row in reader:
       if int(row["marks"]) > 60:
         print("Above 60",row["Name"], row["marks"])

students = [
    {"Name": "Arun", "marks": 80},
    {"Name": "Priya", "marks": 40},
    {"Name": "Rahul", "marks": 90},
    {"Name": "Divya", "marks": 50},
    {"Name": "Karthik", "marks": 75}]

with open("students.json", "w") as file:
    json.dump(students, file, indent=2)

print("\nStudents from JSON:")

with open("students.json", "r") as file:
    data = json.load(file)

    for student in data:
        print(student)


try:
    with open("missing.txt", "r") as file:
        content = file.read()
        print(content)

except FileNotFoundError:
    print("\nmissing.txt -> File not found")