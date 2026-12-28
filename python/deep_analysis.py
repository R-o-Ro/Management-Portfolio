# Import libraries for data analysis and visualisation
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load the engineered dataset created earlier
df = pd.read_csv("data/processed/workforce_engineered.csv")

# Display basic information to confirm successful loading
print("Dataset loaded successfully!")
print("Dataset shape:", df.shape)

# Check whether the dataset contains missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum().sum())

# Check the distribution of employees who stayed and left
print("\n--- ATTRITION DISTRIBUTION ---")
print(df["Attrition"].value_counts())


# --------------------------------------------------
# ANALYSIS 1: Compare employees who stayed vs left
# --------------------------------------------------

# Select important numerical variables for comparison
numeric_columns = [
    "Age",
    "MonthlyIncome",
    "YearsAtCompany",
    "YearsInCurrentRole",
    "YearsWithCurrManager",
    "TotalWorkingYears",
    "JobSatisfaction",
    "WorkLifeBalance",
    "DistanceFromHome"
]

# Calculate the average value of each variable for both groups
attrition_comparison = df.groupby("Attrition")[numeric_columns].mean()

# Round values to two decimal places for readability
attrition_comparison = attrition_comparison.round(2)

print("\n--- EMPLOYEE COMPARISON BY ATTRITION ---")
print(attrition_comparison)


# --------------------------------------------------
# ANALYSIS 2: Attrition rate by department
# --------------------------------------------------

# Group employees by department and calculate attrition metrics
department_analysis = df.groupby("Department").agg(
    TotalEmployees=("EmployeeNumber", "count"),
    EmployeesLeft=("Attrition_Flag", "sum"),
    AttritionRate=("Attrition_Flag", "mean")
)

# Convert attrition rate from decimal to percentage
department_analysis["AttritionRate"] *= 100

# Sort departments by highest attrition rate
department_analysis = department_analysis.sort_values(
    by="AttritionRate",
    ascending=False
)

print("\n--- DEPARTMENT ATTRITION ANALYSIS ---")
print(department_analysis.round(2))


# --------------------------------------------------
# ANALYSIS 3: Attrition rate by overtime
# --------------------------------------------------

# Compare attrition between employees who work overtime and those who do not
overtime_analysis = df.groupby("OverTime").agg(
    TotalEmployees=("EmployeeNumber", "count"),
    EmployeesLeft=("Attrition_Flag", "sum"),
    AttritionRate=("Attrition_Flag", "mean")
)

# Convert the rate into percentage
overtime_analysis["AttritionRate"] *= 100

print("\n--- OVERTIME ATTRITION ANALYSIS ---")
print(overtime_analysis.round(2))


# --------------------------------------------------
# ANALYSIS 4: Attrition by job role
# --------------------------------------------------

# Calculate attrition metrics for every job role
jobrole_analysis = df.groupby("JobRole").agg(
    TotalEmployees=("EmployeeNumber", "count"),
    EmployeesLeft=("Attrition_Flag", "sum"),
    AttritionRate=("Attrition_Flag", "mean"),
    AverageIncome=("MonthlyIncome", "mean"),
    AverageTenure=("YearsAtCompany", "mean")
)

# Convert attrition rate into percentage
jobrole_analysis["AttritionRate"] *= 100

# Sort job roles by highest attrition rate
jobrole_analysis = jobrole_analysis.sort_values(
    by="AttritionRate",
    ascending=False
)

print("\n--- JOB ROLE ATTRITION ANALYSIS ---")
print(jobrole_analysis.round(2))


# --------------------------------------------------
# ANALYSIS 5: Save analysis results
# --------------------------------------------------

# Save the results as CSV files for future use in Excel and Power BI
department_analysis.to_csv(
    "reports/department_analysis.csv"
)

overtime_analysis.to_csv(
    "reports/overtime_analysis.csv"
)

jobrole_analysis.to_csv(
    "reports/jobrole_analysis.csv"
)

attrition_comparison.to_csv(
    "reports/attrition_comparison.csv"
)

print("\nAll analysis reports saved successfully!")