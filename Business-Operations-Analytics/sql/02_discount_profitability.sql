
-- =====================================================
-- SECTION 2: DISCOUNT AND PROFITABILITY ANALYSIS
-- =====================================================


-- 1. PERFORMANCE BY DISCOUNT BAND
-- Compare revenue and profit across discount levels.

WITH discount_analysis AS (

    SELECT
        CASE
            WHEN discount = 0 THEN '0% - No Discount'
            WHEN discount <= 0.10 THEN '1-10%'
            WHEN discount <= 0.20 THEN '11-20%'
            WHEN discount <= 0.30 THEN '21-30%'
            WHEN discount <= 0.50 THEN '31-50%'
            ELSE 'Above 50%'
        END AS discount_band,

        sales,
        profit,
        discount

    FROM orders
)

SELECT
    discount_band,

    COUNT(*) AS transaction_rows,

    ROUND(SUM(sales), 2) AS revenue,

    ROUND(SUM(profit), 2) AS profit,

    ROUND(
        SUM(profit) * 100.0 / SUM(sales), 2
    ) AS profit_margin,

    ROUND(AVG(discount) * 100, 2) AS average_discount_percent,

    SUM(
        CASE WHEN profit < 0 THEN 1 ELSE 0 END
    ) AS loss_making_rows,

    ROUND(
        SUM(CASE WHEN profit < 0 THEN 1.0 ELSE 0 END)
        * 100.0 / COUNT(*),
        2
    ) AS loss_making_percentage

FROM discount_analysis

GROUP BY discount_band

ORDER BY
    CASE discount_band
        WHEN '0% - No Discount' THEN 1
        WHEN '1-10%' THEN 2
        WHEN '11-20%' THEN 3
        WHEN '21-30%' THEN 4
        WHEN '31-50%' THEN 5
        ELSE 6
    END;


-- 2. DISCOUNT PERFORMANCE BY PRODUCT CATEGORY
-- Identify categories where discounts are associated
-- with particularly weak profitability.

SELECT
    category,

    ROUND(AVG(discount) * 100, 2) AS average_discount_percent,

    ROUND(SUM(sales), 2) AS revenue,

    ROUND(SUM(profit), 2) AS profit,

    ROUND(
        SUM(profit) * 100.0 / SUM(sales), 2
    ) AS profit_margin,

    COUNT(*) AS transaction_rows,

    SUM(
        CASE WHEN profit < 0 THEN 1 ELSE 0 END
    ) AS loss_making_rows

FROM orders

GROUP BY category

ORDER BY profit_margin ASC;


-- 3. DISCOUNT PERFORMANCE BY MARKET
-- Compare discounting and profitability geographically.

SELECT
    market,

    ROUND(AVG(discount) * 100, 2) AS average_discount_percent,

    ROUND(SUM(sales), 2) AS revenue,

    ROUND(SUM(profit), 2) AS profit,

    ROUND(
        SUM(profit) * 100.0 / SUM(sales), 2
    ) AS profit_margin

FROM orders

GROUP BY market

ORDER BY profit_margin ASC;


-- 4. HIGH-DISCOUNT LOSS-MAKING PRODUCTS
-- Identify products that have both substantial revenue
-- and negative total profit under higher discounting.

SELECT
    product_id,
    product_name,
    category,
    sub_category,

    COUNT(*) AS transaction_rows,

    ROUND(AVG(discount) * 100, 2) AS average_discount_percent,

    ROUND(SUM(sales), 2) AS revenue,

    ROUND(SUM(profit), 2) AS total_profit

FROM orders

WHERE discount > 0.30

GROUP BY
    product_id,
    product_name,
    category,
    sub_category

HAVING SUM(profit) < 0

ORDER BY total_profit ASC

LIMIT 20;
