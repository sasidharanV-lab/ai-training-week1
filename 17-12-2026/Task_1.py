
import numpy as np
import pandas as pd

marks = np.array([
    [70, 80, 90],
    [60, 75, 85],
    [88, 92, 79],
    [55, 65, 70]
])

print("------------------")
print("Original Marks:", marks)
print("------------------")

print("\nShape:", marks.shape)
print("Data Type:", marks.dtype)
print("Size:", marks.size)
print("------------------")


print("\nFirst two students - Last subject:")
print(marks[:2, -1])

student_avg = np.mean(marks, axis=1)
print("\nStudent averages:", student_avg)

subject_avg = np.mean(marks, axis=0)
print("Subject averages:", subject_avg)
print("----------------------------------------------")

grace_marks = marks + 5

print("\nMarks after adding grace marks:")
print(grace_marks)


weights = np.array([0.3, 0.3, 0.4])

weighted_scores = np.dot(marks, weights)

print("\nWeighted scores:", weighted_scores)

print("----------------------------------------------")

numbers = np.arange(12)

reshaped = numbers.reshape(3, 4)

print("\nOriginal array:")
print(numbers)

print("\nReshaped array (3x4):")
print(reshaped)



print("\nTotal marks:", np.sum(marks),"\n\n")

# =====================================
# TASK 2  
# =====================================

print( "-----------Task 2------------\n\n" )



df = pd.read_csv("17-12-2026/employees.csv")

print("COMPLETE DATAFRAME\n")
print(df)
print("------------------")

print("\nFIRST 5 RECORDS\n")
print(df.head())
print("----------------------------------------------")

# 3. DataFrame information

print("\nDATAFRAME INFORMATION\n")
df.info()
print("----------------------------------------------")


print("\nSTATISTICAL DESCRIPTION\n")
print(df.describe())
print("----------------------------------------------")


print("\nEMPLOYEE NAMES\n")
print(df["name"])
print("----------------------------------------------")


print("\nNAME AND SALARY\n")
print(df[["name", "salary"]])
print("----------------------------------------------")

print("\nCHENNAI EMPLOYEES\n")

chennai_employees = df.loc[
    df["city"] == "Chennai", "name"
]

print("Chennai :",", ".join(chennai_employees))
print("----------------------------------------------")


print("\nILOC SLICING\n")

result = df.iloc[0:3, 1:3]
print(result)
print("----------------------------------------------")

print("\nSALARY ABOVE 50000\n")

high_salary = df[df["salary"] > 50000]
print(high_salary)
print("----------------------------------------------")
print("Salary above 50000:", len(high_salary), "employees")
print("----------------------------------------------")


print("\nIT DEPARTMENT\n")

it_employees = df[df["department"] == "IT"]
print("IT Department : ",", ".join(it_employees["name"]))
print("----------------------------------------------")

