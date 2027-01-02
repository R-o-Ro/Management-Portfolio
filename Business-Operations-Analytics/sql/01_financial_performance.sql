
-- =====================================================
-- BUSINESS OPERATIONS & STRATEGIC PERFORMANCE
-- SECTION 1: FINANCIAL PERFORMANCE ANALYSIS
-- =====================================================


-- 1. OVERALL BUSINESS PERFORMANCE
-- Calculate total revenue, profit, profit margin,
-- transaction volume, and unique order count.

SELECT
    COUNT(*) AS total_transaction_rows,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(
        SUM(profit) * 100.0 / SUM(sales), 2
    ) AS overall_profit_margin
FROM orders;


-- 2. YEARLY FINANCIAL PERFORMANCE
-- Compare revenue and profitability across years.

SELECT
    order_year,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit,
    ROUND(
        SUM(profit) * 100.0 / SUM(sales), 2
    ) AS profit_margin
FROM orders
GROUP BY order_year
ORDER BY order_year;


-- 3. YEAR-ON-YEAR REVENUE AND PROFIT GROWTH
-- Use LAG to compare each year with the previous year.

WITH yearly_performance AS (
    SELECT
        order_year,
        SUM(sales) AS revenue,
        SUM(profit) AS profit
    FROM orders
    GROUP BY order_year
),

growth_analysis AS (
    SELECT
        order_year,
        revenue,
        profit,

        LAG(revenue) OVER (
            ORDER BY order_year
        ) AS previous_year_revenue,

        LAG(profit) OVER (
            ORDER BY order_year
        ) AS previous_year_profit

    FROM yearly_performance
)

SELECT
    order_year,
    ROUND(revenue, 2) AS revenue,
    ROUND(profit, 2) AS profit,

    ROUND(
        (revenue - previous_year_revenue)
        * 100.0 / NULLIF(previous_year_revenue, 0),
        2
    ) AS revenue_growth_percent,

    ROUND(
        (profit - previous_year_profit)
        * 100.0 / NULLIF(ABS(previous_year_profit), 0),
        2
    ) AS profit_growth_percent

FROM growth_analysis
ORDER BY order_year;


-- 4. MARKET-WISE FINANCIAL PERFORMANCE
-- Identify the strongest and weakest markets.

SELECT
    market,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit,

    ROUND(
        SUM(profit) * 100.0 / SUM(sales), 2
    ) AS profit_margin,

    ROUND(AVG(discount) * 100, 2) AS average_discount_percent

FROM orders
GROUP BY market
ORDER BY profit DESC;


-- 5. CATEGORY AND SUB-CATEGORY PROFITABILITY
-- Identify profitable and loss-making product areas.

SELECT
    category,
    sub_category,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit,

    ROUND(
        SUM(profit) * 100.0 / SUM(sales), 2
    ) AS profit_margin

FROM orders
GROUP BY category, sub_category
ORDER BY profit ASC;
