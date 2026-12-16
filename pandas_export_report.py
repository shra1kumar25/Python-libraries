
import pandas as pd

# Read employee Excel file
df = pd.read_excel("data/employees.xlsx")

# Standardize department names
df["Department"] = df["Department"].str.strip().str.title()

# Generate department-wise summary
department_report = df.groupby("Department").agg(
    Employee_Count=("Employee ID", "count"),
    Average_Salary=("Salary", "mean"),
    Maximum_Salary=("Salary", "max"),
    Total_Salary=("Salary", "sum")
).reset_index()

# Get top 3 highest-paid employees
top_earners = df.nlargest(3, "Salary")

# Export all reports into one Excel workbook
with pd.ExcelWriter(
    "reports/pandas_employee_analysis.xlsx",
    engine="openpyxl"
) as writer:

    df.to_excel(
        writer,
        sheet_name="Employees",
        index=False
    )

    department_report.to_excel(
        writer,
        sheet_name="Department Summary",
        index=False
    )

    top_earners.to_excel(
        writer,
        sheet_name="Top Earners",
        index=False
    )

print("Excel report generated successfully!")

print("\nDepartment Summary:")
print(department_report)

print("\nTop Earners:")
print(top_earners)

