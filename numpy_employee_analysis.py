
import pandas as pd
import numpy as np

# Read employee Excel data
df = pd.read_excel("data/employees.xlsx")

# Convert salary column into NumPy array
salaries = df["Salary"].to_numpy()

# NumPy calculations
total_salary = np.sum(salaries)
average_salary = np.mean(salaries)
median_salary = np.median(salaries)
maximum_salary = np.max(salaries)
minimum_salary = np.min(salaries)
standard_deviation = np.std(salaries)

# Create employee analysis report
analysis = pd.DataFrame({
    "Metric": [
        "Total Salary",
        "Average Salary",
        "Median Salary",
        "Maximum Salary",
        "Minimum Salary",
        "Standard Deviation"
    ],
    "Value": [
        total_salary,
        average_salary,
        median_salary,
        maximum_salary,
        minimum_salary,
        standard_deviation
    ]
})

# Add 10% increment calculation
df["Salary After 10% Increase"] = salaries * 1.10

# Export reports into Excel
with pd.ExcelWriter(
    "reports/numpy_employee_analysis.xlsx",
    engine="openpyxl"
) as writer:

    df.to_excel(
        writer,
        sheet_name="Employee Analysis",
        index=False
    )

    analysis.to_excel(
        writer,
        sheet_name="Salary Statistics",
        index=False
    )

print("NumPy Employee Analysis Report Created Successfully!")

print("\nSalary Statistics:")
print(analysis)

print("\nEmployee Salary Updates:")
print(df[["Name", "Salary", "Salary After 10% Increase"]])

