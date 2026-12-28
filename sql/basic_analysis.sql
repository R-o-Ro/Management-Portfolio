--view the first 10 rows of the employees table
SELECT *
FROM employees
LIMIT 10;

-- calculate total workforce
SELECT
    COUNT(*) AS total_employees
FROM employees;

-- calculate overall attrition
SELECT
    Attrition,
    COUNT(*) AS employee_count,
    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*) FROM employees),
        2
    ) AS percentage
FROM employees
GROUP BY Attrition;

-- department wise attrition
SELECT
    Department,
    COUNT(*) AS total_employees,
    SUM(Attrition_Flag) AS employees_left,
    ROUND(AVG(Attrition_Flag) * 100, 2)
        AS attrition_rate
FROM employees
GROUP BY Department
ORDER BY attrition_rate DESC;

-- overtime wise attrition
SELECT
    OverTime,
    COUNT(*) AS total_employees,
    SUM(Attrition_Flag) AS employees_left,
    ROUND(AVG(Attrition_Flag) * 100, 2)
        AS attrition_rate
FROM employees
GROUP BY OverTime
ORDER BY attrition_rate DESC;