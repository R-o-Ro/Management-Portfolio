
import pandas as pd
import numpy as np

# Load dataset
file_path = "data/raw/WA_Fn-UseC_-HR-Employee-Attrition.csv"

df = pd.read_csv(file_path)

print("Dataset loaded successfully!")

# 1. Dataset dimensions
print("\n--- DATASET DIMENSIONS ---")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# 2. First five records
print("\n--- FIRST FIVE RECORDS ---")
print(df.head())

# 3. Column information
print("\n--- COLUMN INFORMATION ---")
df.info()

# 4. Missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# 5. Duplicate records
print("\n--- DUPLICATE RECORDS ---")
print("Duplicate rows:", df.duplicated().sum())

# 6. Attrition distribution
print("\n--- ATTRITION DISTRIBUTION ---")
print(df["Attrition"].value_counts())

print("\n--- ATTRITION PERCENTAGE ---")
print(
    df["Attrition"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)

# 7. Important HR categories
print("\n--- IMPORTANT HR COLUMNS ---")

columns = [
    "Attrition",
    "Department",
    "JobRole",
    "OverTime",
    "JobSatisfaction",
    "WorkLifeBalance"
]

for col in columns:
    print(f"\n{col}:")
    print(df[col].value_counts())

# 8. identify unnecessary columns

print("\n--- UNIQUE VALUE COUNTS ---")

check_columns = [
    "EmployeeCount",
    "Over18",
    "StandardHours"
]

for col in check_columns:
    print(f"\n{col}:")
    print(df[col].value_counts())


print("\n--- EMPLOYEE IDENTIFIER CHECK ---")

print("Unique employee numbers:", df["EmployeeNumber"].nunique())
print("Total records:", len(df))


print("\n--- NUMERICAL DATA SUMMARY ---")

print(df.describe().T.round(2))

# Create a separate copy of the original dataset
df_clean = df.copy()

# Remove columns that have only one unique value
columns_to_remove = [
    "EmployeeCount",
    "Over18",
    "StandardHours"
]

df_clean = df_clean.drop(columns=columns_to_remove)

print("\n--- CLEANING RESULTS ---")

print("Original shape:", df.shape)
print("Cleaned shape:", df_clean.shape)

print("Removed columns:", columns_to_remove)


# Create a separate copy of the original dataset
df_clean = df.copy()

# Remove columns that have only one unique value
columns_to_remove = [
    "EmployeeCount",
    "Over18",
    "StandardHours"
]

df_clean = df_clean.drop(columns=columns_to_remove)

print("\n--- CLEANING RESULTS ---")

print("Original shape:", df.shape)
print("Cleaned shape:", df_clean.shape)

print("Removed columns:", columns_to_remove)

print("\n--- CLEANED DATA VALIDATION ---")

print("Missing values:", df_clean.isnull().sum().sum())

print("Duplicate rows:", df_clean.duplicated().sum())

print(
    "Unique employee IDs:",
    df_clean["EmployeeNumber"].nunique()
)

print("Total records:", len(df_clean))

# Save cleaned dataset
output_path = "data/processed/workforce_cleaned.csv"

df_clean.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")