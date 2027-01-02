
-- ============================================================
-- PROJECT 2: BUSINESS OPERATIONS & STRATEGIC PERFORMANCE
-- FILE: 04_operational_efficiency.sql
-- PURPOSE: Analyse shipping efficiency, delivery times,
--          order priorities, regional performance and returns.
-- ============================================================


-- ============================================================
-- QUERY 1: SHIPPING MODE PERFORMANCE
-- Compare shipping modes on revenue, profitability,
-- delivery duration and return rates.
-- ============================================================

SELECT
    ship_mode,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit,
    ROUND(SUM(profit) * 100.0 / SUM(sales), 2) AS profit_margin,
    ROUND(AVG(delivery_days), 2) AS average_delivery_days,
    COUNT(DISTINCT CASE
        WHEN is_returned = 1 THEN order_id
    END) AS returned_orders,
    ROUND(
        COUNT(DISTINCT CASE
            WHEN is_returned = 1 THEN order_id
        END) * 100.0 / COUNT(DISTINCT order_id),
        2
    ) AS return_rate
FROM orders
GROUP BY ship_mode
ORDER BY average_delivery_days;


-- ============================================================
-- QUERY 2: DELIVERY TIME DISTRIBUTION
-- Group orders by delivery duration to understand
-- the distribution of shipping times.
-- ============================================================

SELECT
    CASE
        WHEN delivery_days <= 2 THEN '0-2 Days'
        WHEN delivery_days <= 4 THEN '3-4 Days'
        ELSE '5-7 Days'
    END AS delivery_group,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit,
    ROUND(AVG(delivery_days), 2) AS average_delivery_days
FROM orders
GROUP BY delivery_group
ORDER BY average_delivery_days;


-- ============================================================
-- QUERY 3: ORDER PRIORITY ANALYSIS
-- Examine whether order priority is associated with
-- delivery duration and profitability.
-- ============================================================

SELECT
    order_priority,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit,
    ROUND(SUM(profit) * 100.0 / SUM(sales), 2) AS profit_margin,
    ROUND(AVG(delivery_days), 2) AS average_delivery_days
FROM orders
GROUP BY order_priority
ORDER BY total_orders DESC;


-- ============================================================
-- QUERY 4: REGIONAL OPERATIONAL PERFORMANCE
-- Compare regions by orders, profitability, delivery times
-- and return rates.
-- ============================================================

SELECT
    region,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit,
    ROUND(SUM(profit) * 100.0 / SUM(sales), 2) AS profit_margin,
    ROUND(AVG(delivery_days), 2) AS average_delivery_days,
    COUNT(DISTINCT CASE
        WHEN is_returned = 1 THEN order_id
    END) AS returned_orders,
    ROUND(
        COUNT(DISTINCT CASE
            WHEN is_returned = 1 THEN order_id
        END) * 100.0 / COUNT(DISTINCT order_id),
        2
    ) AS return_rate
FROM orders
GROUP BY region
ORDER BY total_orders DESC;


-- ============================================================
-- QUERY 5: RETURNS BY PRODUCT CATEGORY AND SUBCATEGORY
-- Identify product categories with relatively high
-- return rates.
-- ============================================================

SELECT
    category,
    sub_category,
    COUNT(DISTINCT order_id) AS total_orders,
    COUNT(DISTINCT CASE
        WHEN is_returned = 1 THEN order_id
    END) AS returned_orders,
    ROUND(
        COUNT(DISTINCT CASE
            WHEN is_returned = 1 THEN order_id
        END) * 100.0 / COUNT(DISTINCT order_id),
        2
    ) AS return_rate,
    ROUND(SUM(sales), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit
FROM orders
GROUP BY category, sub_category
ORDER BY return_rate DESC;
