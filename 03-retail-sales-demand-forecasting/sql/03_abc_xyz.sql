-- ABC-XYZ check (added 2 Jan 2027)
-- Question: do A-class SKUs also have unstable weekly demand?
-- ABC = sales value share (A ~70%, B ~20%, C rest).
-- XYZ = CV of weekly units (X < 0.5, Y 0.5-1.0, Z > 1.0).
-- Assumes transactions imported as `transactions` (see 02 file, Q0).
-- Synthetic practice data, transactions basis only.
-- Note: weeks with zero sales for a SKU are missing in a plain
-- GROUP BY, so build the week spine first and left-join onto it,
-- otherwise slow SKUs look steadier than they are.

WITH weeks AS (
    SELECT DISTINCT date_trunc('week', date) AS week_start
    FROM transactions
),
sku_week AS (
    SELECT p.product_id, w.week_start,
           COALESCE(SUM(t.qty), 0) AS units
    FROM (SELECT DISTINCT product_id FROM transactions) p
    CROSS JOIN weeks w
    LEFT JOIN transactions t
      ON t.product_id = p.product_id
     AND date_trunc('week', t.date) = w.week_start
    GROUP BY p.product_id, w.week_start
),
sku AS (
    SELECT t.product_id,
           MAX(t.category) AS category,
           SUM(t.sales)    AS sales,
           SUM(t.qty)      AS units
    FROM transactions t
    GROUP BY t.product_id
),
variability AS (
    SELECT product_id,
           AVG(units)        AS mean_weekly_units,
           STDDEV_SAMP(units) AS sd_weekly_units,
           STDDEV_SAMP(units) / NULLIF(AVG(units), 0) AS cv
    FROM sku_week
    GROUP BY product_id
),
ranked AS (
    SELECT s.*, v.mean_weekly_units, v.sd_weekly_units, v.cv,
           (SUM(s.sales) OVER (ORDER BY s.sales DESC) - s.sales)
               / SUM(s.sales) OVER () AS share_before
    FROM sku s
    JOIN variability v USING (product_id)
)
SELECT product_id, category, sales, units,
       ROUND(mean_weekly_units, 2) AS mean_weekly_units,
       ROUND(sd_weekly_units, 2)   AS sd_weekly_units,
       ROUND(cv, 3)                AS cv,
       CASE WHEN share_before < 0.70 THEN 'A'
            WHEN share_before < 0.90 THEN 'B' ELSE 'C' END AS abc,
       CASE WHEN cv < 0.5 THEN 'X'
            WHEN cv < 1.0 THEN 'Y' ELSE 'Z' END AS xyz
FROM ranked
ORDER BY sales DESC;

-- Summary used in the README: on this data 119 of 120 SKUs come out
-- X, and median CV is almost the same in A (0.410), B (0.411) and
-- C (0.417). A-class here is about price, not jumpy demand.
