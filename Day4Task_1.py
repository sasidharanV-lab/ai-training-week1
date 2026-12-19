
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("17-12-2026/employees.csv")
print("---------------------------------------------")
print(df)
print("---------------------------------------------")

avg_sal = df.groupby("department")["salary"].mean()

plt.bar(avg_sal.index, avg_sal.values)

plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")

for i, value in enumerate(avg_sal.values):
    plt.text(i, value, round(value, 2), ha="center")

plt.savefig("average_salary.png")
plt.show()

plt.hist(df["salary"], bins=5)

plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")

plt.savefig("salary_histogram.png")
plt.show()



for department in df["department"].unique():

    data = df[df["department"] == department]

    plt.scatter(
        data["id"],
        data["salary"],
        label=department
    )

plt.title("Employee id vs Salary")
plt.xlabel("Employee id")
plt.ylabel("Salary")

plt.legend()

plt.savefig("employee_scatter.png")
plt.show()

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]

sales = [12, 15, 14, 18, 22, 25]

plt.plot(months, sales, marker="o", label="Sales")

plt.title("Monthly Sales")
plt.xlabel("Months")
plt.ylabel("Sales")

plt.legend()

plt.savefig("monthly_sales.png")
plt.show()
