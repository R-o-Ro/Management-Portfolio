
-- ============================================================
-- PROJECT 2: BUSINESS OPERATIONS & STRATEGIC PERFORMANCE
-- FILE: 05_strategic_analysis.sql
-- PURPOSE: Advanced strategic analysis using SQL window
--          functions, rankings, concentration and growth.
-- DATABASE: SQLite
-- ============================================================


-- ============================================================
-- QUERY 1: CUSTOMER REVENUE CONCENTRATION (PARETO ANALYSIS)
-- Divide customers into ten revenue groups.
-- Calculate each group's share of total revenue and
-- cumulative revenue contribution.
-- ============================================================

WITH customer_revenue AS (
    SELECT
        customer_id,
        customer_name,
        SUM(sales) AS total_revenue
    FROM orders
    GROUP BY customer_id, customer_name
),

ranked_customers AS (
    SELECT
        customer_id,
        customer_name,
        total_revenue,
        NTILE(10) OVER (
            ORDER BY total_revenue DESC
        ) AS revenue_decile
    FROM customer_revenue
),

decile_summary AS (
    SELECT
        revenue_decile,
        COUNT(*) AS customer_count,
        SUM(total_revenue) AS revenue
    FROM ranked_customers
    GROUP BY revenue_decile
),

total_revenue AS (
    SELECT SUM(sales) AS total_sales
    FROM orders
)

SELECT
    d.revenue_decile,
    d.customer_count,
    ROUND(d.revenue, 2) AS revenue,

    ROUND(
        d.revenue * 100.0 / t.total_sales,
        2
    ) AS revenue_contribution_percent,

    ROUND(
        SUM(d.revenue) OVER (
            ORDER BY d.revenue_decile
            ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
        ) * 100.0 / t.total_sales,
        2
    ) AS cumulative_revenue_percent

FROM decile_summary d
CROSS JOIN total_revenue t
ORDER BY d.revenue_decile;


-- ============================================================
-- QUERY 2: PRODUCT PROFITABILITY RANKING
-- Rank subcategories within their respective categories
-- by profit margin and total profit.
-- ============================================================

WITH product_performance AS (
    SELECT
        category,
        sub_category,
        COUNT(DISTINCT order_id) AS total_orders,
        SUM(sales) AS revenue,
        SUM(profit) AS profit,
        SUM(profit) * 100.0 / SUM(sales) AS profit_margin
    FROM orders
    GROUP BY category, sub_category
)

SELECT
    category,
    sub_category,
    total_orders,
    ROUND(revenue, 2) AS revenue,
    ROUND(profit, 2) AS profit,
    ROUND(profit_margin, 2) AS profit_margin,

    RANK() OVER (
        PARTITION BY category
        ORDER BY profit_margin DESC
    ) AS margin_rank,

    RANK() OVER (
        PARTITION BY category
        ORDER BY profit DESC
    ) AS profit_rank

FROM product_performance
ORDER BY category, margin_rank;


-- ============================================================
-- QUERY 3: YEAR-OVER-YEAR MARKET GROWTH
-- Compare market revenue and profit across years.
-- LAG() retrieves the previous year's performance.
-- ============================================================

WITH yearly_market_performance AS (
    SELECT
        market,
        order_year,
        COUNT(DISTINCT order_id) AS total_orders,
        SUM(sales) AS revenue,
        SUM(profit) AS profit,
        SUM(profit) * 100.0 / SUM(sales) AS profit_margin
    FROM orders
    GROUP BY market, order_year
),

growth_analysis AS (
    SELECT
        market,
        order_year,
        total_orders,
        revenue,
        profit,
        profit_margin,

        LAG(revenue) OVER (
            PARTITION BY market
            ORDER BY order_year
        ) AS previous_year_revenue,

        LAG(profit) OVER (
            PARTITION BY market
            ORDER BY order_year
        ) AS previous_year_profit

    FROM yearly_market_performance
)

SELECT
    market,
    order_year,
    total_orders,
    ROUND(revenue, 2) AS revenue,
    ROUND(profit, 2) AS profit,
    ROUND(profit_margin, 2) AS profit_margin,

    ROUND(
        (revenue - previous_year_revenue) * 100.0
        / NULLIF(previous_year_revenue, 0),
        2
    ) AS revenue_growth_percent,

    ROUND(
        (profit - previous_year_profit) * 100.0
        / NULLIF(ABS(previous_year_profit), 0),
        2
    ) AS profit_growth_percent

FROM growth_analysis
ORDER BY market, order_year;


-- ============================================================
-- QUERY 4: QUARTERLY SALES AND PROFITABILITY TRENDS
-- Compare every quarter with the immediately preceding
-- quarter, including transitions between calendar years.
-- ============================================================

WITH quarterly_performance AS (
    SELECT
        order_year,
        order_quarter,
        (order_year * 4 + order_quarter) AS quarter_index,
        COUNT(DISTINCT order_id) AS total_orders,
        SUM(sales) AS revenue,
        SUM(profit) AS profit,
        SUM(profit) * 100.0 / SUM(sales) AS profit_margin
    FROM orders
    GROUP BY order_year, order_quarter
),

quarterly_comparison AS (
    SELECT
        *,
        LAG(revenue) OVER (
            ORDER BY quarter_index
        ) AS previous_quarter_revenue
    FROM quarterly_performance
)

SELECT
    order_year,
    order_quarter,
    total_orders,
    ROUND(revenue, 2) AS revenue,
    ROUND(profit, 2) AS profit,
    ROUND(profit_margin, 2) AS profit_margin,

    ROUND(
        revenue - previous_quarter_revenue,
        2
    ) AS revenue_change_from_previous_quarter,

    ROUND(
        (revenue - previous_quarter_revenue) * 100.0
        / NULLIF(previous_quarter_revenue, 0),
        2
    ) AS revenue_growth_percent

FROM quarterly_comparison
ORDER BY quarter_index;


-- ============================================================
-- QUERY 5: DISCOUNT EXPOSURE AND PROFITABILITY BY MARKET
-- Compare discount bands across markets to identify
-- where high discounts coincide with weak profitability.
-- ============================================================

WITH market_discount_analysis AS (
    SELECT
        market,

        CASE
            WHEN discount = 0 THEN '0% - No Discount'
            WHEN discount <= 0.10 THEN '1-10%'
            WHEN discount <= 0.20 THEN '11-20%'
            WHEN discount <= 0.30 THEN '21-30%'
            WHEN discount <= 0.50 THEN '31-50%'
            ELSE 'Above 50%'
        END AS discount_band,

        COUNT(*) AS transaction_rows,
        COUNT(DISTINCT order_id) AS total_orders,
        SUM(sales) AS revenue,
        SUM(profit) AS profit

    FROM orders
    GROUP BY market, discount_band
)

SELECT
    market,
    discount_band,
    transaction_rows,
    total_orders,
    ROUND(revenue, 2) AS revenue,
    ROUND(profit, 2) AS profit,

    ROUND(
        profit * 100.0 / NULLIF(revenue, 0),
        2
    ) AS profit_margin

FROM market_discount_analysis
ORDER BY market, discount_band;
