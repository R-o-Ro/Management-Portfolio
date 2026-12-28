
-- WORKFORCE ANALYTICS PROJECT
-- SQL JOIN AND JOB ROLE ANALYSIS

-- QUERY 1: Department-level attrition summary
-- Use a CTE to calculate attrition statistics for each department.

WITH department_summary AS (
    SELECT
        Department,
        COUNT(*) AS TotalEmployees,
        SUM(Attrition_Flag) AS EmployeesLeft,
        ROUND(AVG(Attrition_Flag) * 100, 2) AS AttritionRate
    FROM employees
    GROUP BY Department
)

-- Join department statistics with individual employee records.
-- This allows us to see each employee alongside their department's metrics.

SELECT
    e.EmployeeNumber,
    e.Department,
    e.JobRole,
    e.Attrition,
    d.TotalEmployees,
    d.EmployeesLeft,
    d.AttritionRate
FROM employees AS e
INNER JOIN department_summary AS d
    ON e.Department = d.Department
WHERE d.AttritionRate > 15
ORDER BY d.AttritionRate DESC;


-- QUERY 2: Employees who left from high-attrition departments
-- Filter the joined data to include only employees who left.

WITH department_summary AS (
    SELECT
        Department,
        COUNT(*) AS TotalEmployees,
        SUM(Attrition_Flag) AS EmployeesLeft,
        ROUND(AVG(Attrition_Flag) * 100, 2) AS AttritionRate
    FROM employees
    GROUP BY Department
)

SELECT
    e.EmployeeNumber,
    e.Department,
    e.JobRole,
    e.YearsAtCompany,
    e.MonthlyIncome,
    d.TotalEmployees,
    d.AttritionRate
FROM employees AS e
INNER JOIN department_summary AS d
    ON e.Department = d.Department
WHERE e.Attrition = 'Yes'
    AND d.AttritionRate > 15
ORDER BY d.AttritionRate DESC;


-- QUERY 3: Attrition analysis by job role
-- Compare employee turnover across different job roles.

SELECT
    JobRole,

    COUNT(*) AS TotalEmployees,

    SUM(Attrition_Flag) AS EmployeesLeft,

    ROUND(AVG(Attrition_Flag) * 100, 2) AS AttritionRate,

    ROUND(AVG(MonthlyIncome), 2) AS AverageMonthlyIncome,

    ROUND(AVG(YearsAtCompany), 2) AS AverageTenure

FROM employees

GROUP BY JobRole

ORDER BY AttritionRate DESC;
