
import numpy as np

# Employee salaries
salaries = np.array([75000, 60000, 45000, 65000, 55000, 80000])

# 1. Original array
print("Original Array:")
print(salaries)

# 2. Reshape into 2 rows and 3 columns
salary_matrix = salaries.reshape(2, 3)

print("\nReshaped Array:")
print(salary_matrix)

# 3. Check dimensions
print("\nDimensions:")
print(salary_matrix.ndim)

# 4. Check shape
print("\nShape:")
print(salary_matrix.shape)

# 5. Sum all elements
print("\nTotal Salary:")
print(np.sum(salary_matrix))

# 6. Sum row-wise (axis=1)
print("\nRow-wise Sum:")
print(np.sum(salary_matrix, axis=1))

# 7. Sum column-wise (axis=0)
print("\nColumn-wise Sum:")
print(np.sum(salary_matrix, axis=0))

# 8. Find maximum salary position
print("\nMaximum Salary Index:")
print(np.argmax(salaries))

# 9. Find minimum salary position
print("\nMinimum Salary Index:")
print(np.argmin(salaries))

