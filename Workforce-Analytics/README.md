# Workforce Analytics & Employee Retention Strategy

## Project Overview

An HR analytics project focused on understanding employee attrition patterns, identifying workforce segments with higher turnover, and developing data-driven employee retention recommendations.

The project uses Python, SQL, Excel and Power BI to transform raw employee data into actionable HR insights.

## Business Objectives

- Analyse overall employee attrition and retention.
- Identify departments and job roles with higher turnover.
- Examine the relationship between overtime and attrition.
- Investigate attrition patterns across age groups and employee tenure.
- Develop evidence-based HR recommendations to improve employee retention.

## Tools & Technologies

- **Python:** Pandas, NumPy, Matplotlib, Seaborn
- **SQL:** SQLite
- **Power BI:** Data modelling, DAX measures, interactive dashboards
- **Excel:** Data inspection and analysis
- **VS Code:** Development environment

## Project Workflow

### 1. Data Understanding & Cleaning
- Examined 1,470 employee records and 35 original columns.
- Checked missing values and duplicate records.
- Removed three constant columns.
- Retained EmployeeNumber as an employee identifier.

### 2. Feature Engineering
Created additional analytical features:
- Attrition_Flag
- TenureGroup
- AgeGroup
- IncomeBand

### 3. SQL Analysis
Performed workforce analysis using:
- Aggregations and grouping
- Conditional filtering
- Common Table Expressions (CTEs)
- Joins
- Department-wise and job-role-wise attrition analysis

### 4. Python Analysis
Performed:
- Attrition distribution analysis
- Employee group comparisons
- Correlation analysis
- Department, overtime, tenure and job-role analysis
- Data visualisation

### 5. Power BI Dashboard
Developed an interactive HR analytics dashboard featuring:
- Total employees
- Employees who left
- Attrition rate
- Retention rate
- Department-wise attrition
- Overtime-wise attrition
- Tenure-wise attrition
- Job-role-wise attrition
- Age-group-wise attrition
- Department workforce distribution

Added interactive slicers for department, job role, gender and overtime.

### 6. Business Insights & Recommendations
Translated analytical findings into practical HR recommendations covering employee onboarding, workload management, role-specific retention and early-career development.

## Key Findings

| Analysis | Key Finding |
|---|---|
| Overall attrition | 16.12% |
| Sales department | 20.63% attrition |
| Overtime employees | 30.53% attrition |
| New-tenure employees | 29.82% attrition |
| Sales Representatives | 39.76% attrition |
| Employees aged 18–25 | 35.77% attrition |
| Low income band | 29.27% attrition |

## HR Recommendations

1. Review overtime allocation and workload distribution.
2. Strengthen onboarding and early-career employee support.
3. Investigate retention challenges in high-attrition job roles.
4. Examine compensation, career progression and employee satisfaction.
5. Use employee feedback and workforce analytics to support retention initiatives.

## Dataset

IBM HR Analytics Employee Attrition & Performance dataset.

- 1,470 employee records
- 35 original columns
- Synthetic dataset intended for analytical practice

## Important Limitation

The dataset is synthetic. Observed relationships indicate associations rather than causation. The recommendations would require validation against actual organisational data and employee feedback before implementation.

## Skills Demonstrated

Python | SQL | Power BI | DAX | Data Cleaning | Feature Engineering | Exploratory Data Analysis | Data Visualisation | Workforce Analytics | Business Analysis | HR Analytics