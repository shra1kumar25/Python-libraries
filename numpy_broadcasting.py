
import numpy as np

# Employee salaries
salaries = np.array([75000, 60000, 45000, 65000, 55000])

# 1. Add a common bonus to every employee
bonus = 5000

print("Salary + Bonus:")
print(salaries + bonus)

# 2. Different bonus for each employee
bonuses = np.array([5000, 3000, 2000, 4000, 2500])

print("\nIndividual Bonuses:")
print(salaries + bonuses)

# 3. Percentage increase
print("\n10% Salary Increase:")
print(salaries * 1.10)

# 4. Apply department-wise increments
increments = np.array([1.10, 1.05, 1.15, 1.08, 1.12])

print("\nDifferent Percentage Increments:")
print(salaries * increments)

# 5. Broadcasting with a 2D array
salary_matrix = np.array([
    [75000, 60000, 45000],
    [65000, 55000, 80000]
])

department_bonus = np.array([5000, 3000, 2000])

print("\n2D Array + Department Bonus:")
print(salary_matrix + department_bonus)

