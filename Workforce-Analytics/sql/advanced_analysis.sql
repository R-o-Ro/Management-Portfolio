-- employees who left the company and worked overtime
SELECT
    EmployeeNumber,
    Department,
    JobRole,
    OverTime,
    YearsAtCompany
FROM employees
WHERE Attrition = 'Yes'
AND OverTime = 'Yes';

-- Classify employees based on their monthly income
SELECT
    EmployeeNumber,
    MonthlyIncome,
    CASE
        WHEN MonthlyIncome < 3000 THEN 'Low Income'
        WHEN MonthlyIncome < 6000 THEN 'Medium Income'
        ELSE 'High Income'
    END AS IncomeCategory
FROM employees
LIMIT 20;

-- Find departments with an attrition rate above 15%

SELECT
    Department,
    COUNT(*) AS TotalEmployees,
    SUM(Attrition_Flag) AS EmployeesLeft,
    ROUND(AVG(Attrition_Flag) * 100, 2) AS AttritionRate
FROM employees
GROUP BY Department
HAVING AVG(Attrition_Flag) > 0.15;

-- Analyse employee attrition across different company-tenure groups
SELECT
    TenureGroup,
    COUNT(*) AS TotalEmployees, -- Total employees in each tenure group
    SUM(Attrition_Flag) AS EmployeesLeft, -- Employees who left
    ROUND(AVG(Attrition_Flag) * 100, 2) AS AttritionRate -- Percentage who left
FROM employees
GROUP BY TenureGroup -- Create one result row per tenure group
ORDER BY AttritionRate DESC; -- Show highest attrition first

-- Compare attrition rates across employee age groups
SELECT
    AgeGroup,
    COUNT(*) AS TotalEmployees,
    SUM(Attrition_Flag) AS EmployeesLeft,
    ROUND(AVG(Attrition_Flag) * 100, 2) AS AttritionRate
FROM employees
GROUP BY AgeGroup
ORDER BY AttritionRate DESC;

-- Investigate whether attrition differs across income bands
SELECT
    IncomeBand,
    COUNT(*) AS TotalEmployees,
    SUM(Attrition_Flag) AS EmployeesLeft,
    ROUND(AVG(Attrition_Flag) * 100, 2) AS AttritionRate
FROM employees
GROUP BY IncomeBand
ORDER BY AttritionRate DESC;

-- Compare attrition across overtime and job satisfaction combinations
SELECT
    OverTime,
    JobSatisfaction,
    COUNT(*) AS TotalEmployees,
    SUM(Attrition_Flag) AS EmployeesLeft,
    ROUND(AVG(Attrition_Flag) * 100, 2) AS AttritionRate
FROM employees
GROUP BY OverTime, JobSatisfaction -- Group by both variables
ORDER BY AttritionRate DESC;