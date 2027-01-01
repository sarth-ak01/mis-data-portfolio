-- When does the second order happen? (1 Jan 2027)
-- Only customers with a first order on/before 2024-12-31 are counted,
-- so everyone had at least 12 months to repeat. Without this filter,
-- recent customers look like non-repeaters just because time has not passed.

WITH ranked AS (
    SELECT customer_id, order_date,
           ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date) AS order_no
    FROM transactions
),
gaps AS (
    SELECT f.customer_id,
           f.order_date AS first_order,
           s.order_date AS second_order,
           s.order_date - f.order_date AS gap_days
    FROM ranked f
    LEFT JOIN ranked s
      ON s.customer_id = f.customer_id AND s.order_no = 2
    WHERE f.order_no = 1
      AND f.order_date <= DATE '2024-12-31'
)
SELECT
    COUNT(*)                                              AS mature_customers,
    COUNT(second_order)                                   AS ever_repeated,
    ROUND(COUNT(second_order) * 100.0 / COUNT(*), 1)      AS repeat_pct,
    COUNT(*) FILTER (WHERE gap_days <= 30)                AS within_30d,
    COUNT(*) FILTER (WHERE gap_days <= 60)                AS within_60d,
    COUNT(*) FILTER (WHERE gap_days <= 90)                AS within_90d,
    PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY gap_days) AS median_gap_days
FROM gaps;
