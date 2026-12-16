
import pandas as pd
import numpy as np

# Read existing employee Excel data
df = pd.read_excel("data/employees.xlsx")

# Extract salary column as a NumPy array
salaries = df["Salary"].to_numpy()

print("Employee Salaries:")
print(salaries)

# 1. Total salary
print("\nTotal Salary:")
print(np.sum(salaries))

# 2. Average salary
print("\nAverage Salary:")
print(np.mean(salaries))

# 3. Highest salary
print("\nHighest Salary:")
print(np.max(salaries))

# 4. Lowest salary
print("\nLowest Salary:")
print(np.min(salaries))

# 5. Median salary
print("\nMedian Salary:")
print(np.median(salaries))

# 6. Standard deviation
print("\nStandard Deviation:")
print(np.std(salaries))

# 7. Salary greater than 60000
print("\nEmployees earning more than 60000:")
print(salaries[salaries > 60000])

# 8. Increase every salary by 10%
increased_salaries = salaries * 1.10

print("\nSalaries after 10% increase:")
print(increased_salaries)

