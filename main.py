import pandas as pd
import matplotlib.pyplot as plt

# load employee data
df=pd.read_csv("employees.csv")

# Bar chart
avg_salary=df.groupby("department")["salary"].mean()
plt.figure(figsize=(8,5))
bars=plt.bar(avg_salary.index,avg_salary.values)
plt.title("Average salary per Department")
plt.xlabel("Department")
plt.ylabel("Average salary")

for i,v in enumerate(avg_salary.values):
    plt.text(i,v, round(v),ha="center")
plt.savefig("Bar_chart.png")
plt.show()

# Histogram
plt.hist(df["salary"],bins=5,edgecolor="black")
plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.savefig("Histogram.png")
plt.show()

# Scatter plot
for dept in df["department"].unique():
    data=df[df["department"]==dept]
    plt.scatter(data["id"],data["salary"], label=dept)
plt.title("Employee ID vs salary")
plt.xlabel("ID")
plt.ylabel("Salary")
plt.legend()
plt.savefig("Scatter_plot.png")
plt.show()

# Line chart 
months=["Jan","Feb","Mar","Apr","May","Jun"]
sales=[12,15,14,18,22,25]
plt.plot(months, sales, marker="o")
plt.title("Monthly sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.savefig("Line_chart.png")
plt.show()

print("All charts saved successfullt!")