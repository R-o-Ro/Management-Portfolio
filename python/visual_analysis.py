
# Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the engineered dataset
df = pd.read_csv("data/processed/workforce_engineered.csv")

# Set a consistent visual style for all charts
sns.set_theme(style="whitegrid")


# --------------------------------------------------
# CHART 1: Overall attrition distribution
# --------------------------------------------------

# Count employees who stayed and employees who left
attrition_counts = df["Attrition"].value_counts()

# Create a bar chart
plt.figure(figsize=(7, 5))
sns.barplot(
    x=attrition_counts.index,
    y=attrition_counts.values
)

plt.title("Overall Employee Attrition Distribution")
plt.xlabel("Attrition Status")
plt.ylabel("Number of Employees")

# Save the chart
plt.savefig("reports/overall_attrition.png", dpi=300, bbox_inches="tight")
plt.show()


# --------------------------------------------------
# CHART 2: Attrition by department
# --------------------------------------------------

# Calculate attrition rate for each department
department_rates = (
    df.groupby("Department")["Attrition_Flag"].mean() * 100
).reset_index(name="AttritionRate")

# Sort departments by attrition rate
department_rates = department_rates.sort_values(
    by="AttritionRate",
    ascending=False
)

# Create a horizontal bar chart
plt.figure(figsize=(9, 5))
sns.barplot(
    data=department_rates,
    x="AttritionRate",
    y="Department"
)

plt.title("Employee Attrition Rate by Department")
plt.xlabel("Attrition Rate (%)")
plt.ylabel("Department")

plt.savefig("reports/department_attrition.png", dpi=300, bbox_inches="tight")
plt.show()


# --------------------------------------------------
# CHART 3: Attrition by tenure group
# --------------------------------------------------

# Calculate attrition rate for each tenure group
tenure_rates = (
    df.groupby("TenureGroup", observed=True)["Attrition_Flag"].mean() * 100
).reset_index(name="AttritionRate")

# Create a bar chart
plt.figure(figsize=(9, 5))
sns.barplot(
    data=tenure_rates,
    x="TenureGroup",
    y="AttritionRate"
)

plt.title("Employee Attrition Rate by Tenure Group")
plt.xlabel("Tenure Group")
plt.ylabel("Attrition Rate (%)")

plt.savefig("reports/tenure_attrition.png", dpi=300, bbox_inches="tight")
plt.show()


# --------------------------------------------------
# CHART 4: Attrition by job role
# --------------------------------------------------

# Calculate attrition rate for every job role
jobrole_rates = (
    df.groupby("JobRole")["Attrition_Flag"].mean() * 100
).reset_index(name="AttritionRate")

# Sort job roles from highest to lowest attrition
jobrole_rates = jobrole_rates.sort_values(
    by="AttritionRate",
    ascending=False
)

# Create a horizontal bar chart
plt.figure(figsize=(10, 7))
sns.barplot(
    data=jobrole_rates,
    x="AttritionRate",
    y="JobRole"
)

plt.title("Employee Attrition Rate by Job Role")
plt.xlabel("Attrition Rate (%)")
plt.ylabel("Job Role")

plt.savefig("reports/jobrole_attrition.png", dpi=300, bbox_inches="tight")
plt.show()


# --------------------------------------------------
# CHART 5: Attrition by overtime
# --------------------------------------------------

# Calculate attrition rate for overtime groups
overtime_rates = (
    df.groupby("OverTime")["Attrition_Flag"].mean() * 100
).reset_index(name="AttritionRate")

# Create a bar chart
plt.figure(figsize=(7, 5))
sns.barplot(
    data=overtime_rates,
    x="OverTime",
    y="AttritionRate"
)

plt.title("Employee Attrition Rate by Overtime")
plt.xlabel("Overtime")
plt.ylabel("Attrition Rate (%)")

plt.savefig("reports/overtime_attrition.png", dpi=300, bbox_inches="tight")
plt.show()


print("\nAll five visualisations generated and saved successfully!")
