
import numpy as np

# Employee data: Employee ID, Salary
employees = np.array([
    [101, 75000],
    [102, 60000],
    [103, 45000],
    [104, 65000],
    [105, 55000]
])

print("Employee Array:")
print(employees)

# 1. Check dimensions
print("\nDimensions:")
print(employees.ndim)

# 2. Check shape
print("\nShape:")
print(employees.shape)

# 3. Check total elements
print("\nTotal Elements:")
print(employees.size)

# 4. Get first employee record
print("\nFirst Employee:")
print(employees[0])

# 5. Get all employee IDs
print("\nEmployee IDs:")
print(employees[:, 0])

# 6. Get all salaries
print("\nEmployee Salaries:")
print(employees[:, 1])

# 7. Get salary of second employee
print("\nSecond Employee Salary:")
print(employees[1, 1])

