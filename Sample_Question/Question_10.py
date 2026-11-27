import pandas as pd

df = pd.read_excel(r"G:\Coding\Python in DS\Sample_Question\employee_data.xlsx")
print("First five rows:")
print(df.head())

print("\nMissing values:")
print(df.isnull().sum())

df["Department"] = df["Department"].fillna("Unknown")

df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Salary"] = df["Salary"].fillna(df["Salary"].mean())
df["Experience"] = df["Experience"].fillna(df["Experience"].mean())

df["Age"] = df["Age"].astype(int)
df["Experience"] = df["Experience"].astype(int)
df["Salary"] = df["Salary"].round(2)

df["Salary_Level"] = df["Salary"].apply(
    lambda x: "High" if x >= 60000
    else "Medium" if x >= 40000
    else "Low"
)

df = df.drop_duplicates()
print("\nCleaned DataFrame:")
print(df)

df.to_excel(r"G:\Coding\Python in DS\Sample_Question\cleaned_employee_data.xlsx", index=False)
print("\nCleaned data exported successfully!")