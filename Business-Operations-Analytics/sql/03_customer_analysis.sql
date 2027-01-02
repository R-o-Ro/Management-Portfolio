
-- =====================================================
-- SECTION 3: CUSTOMER PROFITABILITY AND BEHAVIOUR
-- =====================================================


-- 1. CUSTOMER SEGMENT PERFORMANCE

SELECT
    segment,

    COUNT(DISTINCT customer_id) AS unique_customers,
    COUNT(DISTINCT order_id) AS total_orders,

    ROUND(SUM(sales), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit,

    ROUND(
        SUM(profit) * 100.0 / SUM(sales), 2
    ) AS profit_margin,

    ROUND(
        SUM(sales) / COUNT(DISTINCT customer_id), 2
    ) AS revenue_per_customer

FROM orders

GROUP BY segment
ORDER BY profit DESC;


-- 2. REPEAT VS ONE-TIME CUSTOMERS

WITH customer_orders AS (

    SELECT
        customer_id,
        COUNT(DISTINCT order_id) AS order_count,
        SUM(sales) AS total_revenue,
        SUM(profit) AS total_profit

    FROM orders
    GROUP BY customer_id
),

customer_groups AS (

    SELECT
        CASE
            WHEN order_count = 1 THEN 'One-Time Customer'
            WHEN order_count BETWEEN 2 AND 4 THEN 'Repeat Customer'
            ELSE 'Frequent Customer'
        END AS customer_group,

        customer_id,
        order_count,
        total_revenue,
        total_profit

    FROM customer_orders
)

SELECT
    customer_group,

    COUNT(*) AS customer_count,

    ROUND(SUM(total_revenue), 2) AS revenue,

    ROUND(SUM(total_profit), 2) AS profit,

    ROUND(
        AVG(total_revenue), 2
    ) AS average_customer_revenue,

    ROUND(
        SUM(total_profit) * 100.0 / SUM(total_revenue), 2
    ) AS profit_margin

FROM customer_groups

GROUP BY customer_group

ORDER BY revenue DESC;


-- 3. TOP 20 CUSTOMERS BY REVENUE

SELECT
    customer_id,
    customer_name,

    COUNT(DISTINCT order_id) AS total_orders,

    ROUND(SUM(sales), 2) AS total_revenue,

    ROUND(SUM(profit), 2) AS total_profit,

    ROUND(
        SUM(profit) * 100.0 / SUM(sales), 2
    ) AS profit_margin

FROM orders

GROUP BY customer_id, customer_name

ORDER BY total_revenue DESC

LIMIT 20;


-- 4. CUSTOMER REVENUE CONCENTRATION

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

        SUM(total_revenue) OVER (
            ORDER BY total_revenue DESC
            ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
        ) AS cumulative_revenue

    FROM customer_revenue
)

SELECT
    customer_id,
    customer_name,

    ROUND(total_revenue, 2) AS customer_revenue,

    ROUND(
        total_revenue * 100.0 /
        (SELECT SUM(sales) FROM orders),
        2
    ) AS revenue_contribution_percent,

    ROUND(
        cumulative_revenue * 100.0 /
        (SELECT SUM(sales) FROM orders),
        2
    ) AS cumulative_revenue_percent

FROM ranked_customers

ORDER BY total_revenue DESC

LIMIT 30;


-- 5. CUSTOMER PROFITABILITY DISTRIBUTION

WITH customer_profit AS (

    SELECT
        customer_id,
        SUM(sales) AS revenue,
        SUM(profit) AS profit

    FROM orders
    GROUP BY customer_id
)

SELECT
    CASE
        WHEN profit < 0 THEN 'Loss-Making Customers'
        WHEN profit = 0 THEN 'Break-Even Customers'
        ELSE 'Profitable Customers'
    END AS profitability_group,

    COUNT(*) AS customer_count,

    ROUND(SUM(revenue), 2) AS revenue,

    ROUND(SUM(profit), 2) AS profit

FROM customer_profit

GROUP BY profitability_group;
