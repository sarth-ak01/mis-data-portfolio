-- 31 Dec 2026: category aur region wise funnel check.
-- Sawal: leak kisi ek category ya region mein hai, ya har jagah same hai?
-- Data synthetic hai (practice ke liye), real company ka nahi.

-- Category wise
SELECT
    category,
    COUNT(*) AS sessions,
    ROUND(100.0 * SUM(viewed_product) / COUNT(*), 2) AS product_view_pct,
    SUM(purchased) AS purchases,
    ROUND(100.0 * SUM(purchased) / COUNT(*), 2) AS conversion_pct,
    SUM(revenue) AS revenue,
    ROUND(SUM(revenue) / COUNT(*), 1) AS revenue_per_session,
    ROUND(SUM(revenue) / SUM(purchased)) AS avg_order_value,
    SUM(revenue_lost) AS revenue_lost
FROM sessions
GROUP BY category
ORDER BY sessions DESC;

-- Region wise
SELECT
    region,
    COUNT(*) AS sessions,
    ROUND(100.0 * SUM(viewed_product) / COUNT(*), 2) AS product_view_pct,
    SUM(purchased) AS purchases,
    ROUND(100.0 * SUM(purchased) / COUNT(*), 2) AS conversion_pct,
    SUM(revenue) AS revenue,
    ROUND(SUM(revenue) / COUNT(*), 1) AS revenue_per_session,
    ROUND(SUM(revenue) / SUM(purchased)) AS avg_order_value,
    SUM(revenue_lost) AS revenue_lost
FROM sessions
GROUP BY region
ORDER BY sessions DESC;
