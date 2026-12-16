
import pandas as pd

df = pd.read_excel("data/employees.xlsx")

# 1. Sort employees by salary (ascending)
print("Salary: Low to High")
print(df.sort_values(by="Salary"))

# 2. Sort employees by salary (descending)
print("\nSalary: High to Low")
print(df.sort_values(by="Salary", ascending=False))

# 3. Sort employees alphabetically by name
print("\nEmployees: A to Z")
print(df.sort_values(by="Name"))

# 4. Sort by department and then salary
print("\nDepartment and Salary Sorting")
print(
    df.sort_values(
        by=["Department", "Salary"],
        ascending=[True, False]
    )
)

# 5. Display only the top 3 highest-paid employees
print("\nTop 3 Highest-Paid Employees")
print(df.nlargest(3, "Salary"))

# 6. Display only the bottom 2 lowest-paid employees
print("\nBottom 2 Lowest-Paid Employees")
print(df.nsmallest(2, "Salary"))

