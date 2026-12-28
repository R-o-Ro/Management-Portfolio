
# Import libraries for data analysis and visualisation
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the engineered employee dataset
df = pd.read_csv("data/processed/workforce_engineered.csv")

# Select relevant numerical variables for correlation analysis
# EmployeeNumber is excluded because it is only an identifier
selected_columns = [
    "Attrition_Flag",
    "Age",
    "MonthlyIncome",
    "YearsAtCompany",
    "YearsInCurrentRole",
    "YearsWithCurrManager",
    "TotalWorkingYears",
    "JobSatisfaction",
    "WorkLifeBalance",
    "DistanceFromHome",
    "OverTime",
    "JobLevel",
    "NumCompaniesWorked"
]

# Convert overtime into a numerical variable
# Yes = 1 and No = 0
df["OverTime_Flag"] = df["OverTime"].map({"Yes": 1, "No": 0})

# Replace the original overtime column with its numerical version
selected_columns[selected_columns.index("OverTime")] = "OverTime_Flag"

# Calculate the correlation matrix
correlation_matrix = df[selected_columns].corr()

# Display correlations specifically with attrition
attrition_correlation = correlation_matrix["Attrition_Flag"]

# Remove the correlation of Attrition_Flag with itself
attrition_correlation = attrition_correlation.drop("Attrition_Flag")

# Sort variables by the strength of their correlation with attrition
attrition_correlation = attrition_correlation.reindex(
    attrition_correlation.abs().sort_values(ascending=False).index
)

print("\n--- CORRELATION WITH ATTRITION ---")
print(attrition_correlation.round(3))


# --------------------------------------------------
# VISUALISATION 1: Correlation with attrition
# --------------------------------------------------

# Create a horizontal bar chart of correlations
plt.figure(figsize=(10, 7))

sns.barplot(
    x=attrition_correlation.values,
    y=attrition_correlation.index
)

# Add a vertical reference line at zero correlation
plt.axvline(x=0, color="black", linewidth=1)

plt.title("Correlation of Workforce Factors with Attrition")
plt.xlabel("Correlation Coefficient")
plt.ylabel("Workforce Factors")

plt.tight_layout()

# Save the chart for the project report
plt.savefig(
    "reports/attrition_correlation.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# --------------------------------------------------
# VISUALISATION 2: Full correlation heatmap
# --------------------------------------------------

# Create a heatmap to examine relationships between all selected variables
plt.figure(figsize=(12, 9))

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title("Workforce Variables Correlation Heatmap")
plt.tight_layout()

# Save the heatmap
plt.savefig(
    "reports/workforce_correlation_heatmap.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# --------------------------------------------------
# SAVE CORRELATION RESULTS
# --------------------------------------------------

# Export the correlation results for further analysis
attrition_correlation.to_csv(
    "reports/attrition_correlations.csv",
    header=["Correlation"]
)

print("\nCorrelation analysis completed successfully!")
print("Charts and results saved in the reports folder.")
