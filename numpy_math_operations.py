
import numpy as np

# Employee salaries
salaries = np.array([75000, 60000, 45000, 65000, 55000])

# 1. Add 5000 to every salary
print("Salary after adding 5000:")
print(salaries + 5000)

# 2. Subtract 5000 from every salary
print("\nSalary after subtracting 5000:")
print(salaries - 5000)

# 3. Multiply every salary by 2
print("\nSalary multiplied by 2:")
print(salaries * 2)

# 4. Divide every salary by 2
print("\nSalary divided by 2:")
print(salaries / 2)

# 5. Calculate total salary
print("\nTotal Salary:")
print(np.sum(salaries))

# 6. Calculate average salary
print("\nAverage Salary:")
print(np.mean(salaries))

# 7. Calculate cumulative salary
print("\nCumulative Salary:")
print(np.cumsum(salaries))

# 8. Calculate percentage increase of 10%
print("\n10% Salary Increase:")
print(salaries * 0.10)

