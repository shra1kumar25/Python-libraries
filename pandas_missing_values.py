
import pandas as pd

# Create sample employee data with missing values
data = {
    "Employee": ["Sravan", "Rahul", "Anusha", "Kiran", "Arun"],
    "Department": ["Python", "Python", None, "Devops", "Python"],
    "Salary": [75000, None, 45000, 65000, 55000]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

# 1. Identify missing values
print("\nMissing Values:")
print(df.isnull())

# 2. Count missing values per column
print("\nMissing Values Count:")
print(df.isnull().sum())

# 3. Identify available values
print("\nNon-Missing Values:")
print(df.notnull())

# 4. Fill missing department with Unknown
df["Department"] = df["Department"].fillna("Unknown")

# 5. Fill missing salary with average salary
df["Salary"] = df["Salary"].fillna(df["Salary"].mean())

print("\nData After Filling Missing Values:")
print(df)

# 6. Remove rows containing missing values
clean_df = pd.DataFrame(data).dropna()

print("\nData After Removing Missing Rows:")
print(clean_df)

