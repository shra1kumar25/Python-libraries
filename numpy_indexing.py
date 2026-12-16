
import pandas as pd

df = pd.read_excel("data/employees.xlsx")

salaries = df["Salary"].to_numpy()

# 1. First salary
print("First Salary:")
print(salaries[0])

# 2. Last salary
print("\nLast Salary:")
print(salaries[-1])

# 3. First three salaries
print("\nFirst Three Salaries:")
print(salaries[0:3])

# 4. Last two salaries
print("\nLast Two Salaries:")
print(salaries[-2:])

# 5. Salaries from index 1 to 3
print("\nMiddle Salaries:")
print(salaries[1:4])

# 6. Every second salary
print("\nEvery Second Salary:")
print(salaries[::2])

