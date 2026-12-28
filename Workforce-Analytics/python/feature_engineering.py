import pandas as pd
import numpy as np

# Load cleaned dataset
df = pd.read_csv("data/processed/workforce_cleaned.csv")

print("Cleaned dataset loaded successfully!")

# Convert Attrition into numerical format
df["Attrition_Flag"] = df["Attrition"].map({
    "Yes": 1,
    "No": 0
})

print("\n--- ATTRITION FLAG ---")

print(df[["Attrition", "Attrition_Flag"]].head())

print("\nAttrition flag validation:")
print(df["Attrition_Flag"].value_counts())

df["TenureGroup"] = pd.cut(
    df["YearsAtCompany"],
    bins=[-1, 2, 5, 10, float("inf")],
    labels=[
        "New",
        "Early Career",
        "Experienced",
        "Long Tenure"
    ]
)

print("\n--- TENURE GROUP DISTRIBUTION ---")

print(df["TenureGroup"].value_counts().sort_index())

df["AgeGroup"] = pd.cut(
    df["Age"],
    bins=[17, 25, 35, 45, 55, float("inf")],
    labels=[
        "18-25",
        "26-35",
        "36-45",
        "46-55",
        "56+"
    ]
)

print("\n--- AGE GROUP DISTRIBUTION ---")

print(df["AgeGroup"].value_counts().sort_index())

df["IncomeBand"] = pd.qcut(
    df["MonthlyIncome"],
    q=4,
    labels=[
        "Low",
        "Lower-Middle",
        "Upper-Middle",
        "High"
    ]
)

print("\n--- INCOME BAND DISTRIBUTION ---")

print(df["IncomeBand"].value_counts().sort_index())

print("\n--- DEPARTMENT-WISE ATTRITION ---")

department_attrition = df.groupby(
    "Department",
    observed=True
).agg(
    Total_Employees=("EmployeeNumber", "count"),
    Employees_Left=("Attrition_Flag", "sum"),
    Attrition_Rate=("Attrition_Flag", "mean")
)

department_attrition["Attrition_Rate"] *= 100

print(department_attrition.round(2))

print("\n--- OVERTIME-WISE ATTRITION ---")

overtime_attrition = df.groupby(
    "OverTime",
    observed=True
).agg(
    Total_Employees=("EmployeeNumber", "count"),
    Employees_Left=("Attrition_Flag", "sum"),
    Attrition_Rate=("Attrition_Flag", "mean")
)

overtime_attrition["Attrition_Rate"] *= 100

print(overtime_attrition.round(2))

output_path = "data/processed/workforce_engineered.csv"

df.to_csv(output_path, index=False)

print("\nEngineered dataset saved successfully!")
print("Final shape:", df.shape)