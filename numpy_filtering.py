
import numpy as np

salaries = np.array([75000, 60000, 45000, 65000, 55000])

# 1. Salaries greater than 60000
print("Above 60000:")
print(salaries[salaries > 60000])

# 2. Salaries less than 60000
print("\nBelow 60000:")
print(salaries[salaries < 60000])

# 3. Salaries equal to 60000
print("\nEqual to 60000:")
print(salaries[salaries == 60000])

# 4. Salaries between 50000 and 70000
print("\nBetween 50000 and 70000:")
print(salaries[(salaries >= 50000) & (salaries <= 70000)])

# 5. Categorize salaries using np.where()
result = np.where(salaries >= 60000, "High Salary", "Normal Salary")

print("\nSalary Categories:")
print(result)

# 6. Find positions where salary is greater than 60000
positions = np.where(salaries > 60000)

print("\nPositions:")
print(positions)

# 7. Sort salaries
print("\nSorted Salaries:")
print(np.sort(salaries))

# 8. Find unique salaries
print("\nUnique Salaries:")
print(np.unique(salaries))

