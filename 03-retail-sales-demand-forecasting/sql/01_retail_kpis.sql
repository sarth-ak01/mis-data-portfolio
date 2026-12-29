-- Category KPIs (SQLite/PostgreSQL)
SELECT p.category, SUM(t.sales) sales, SUM(t.margin) margin,
  ROUND(100.0*SUM(t.margin)/SUM(t.sales),2) margin_pct, COUNT(*) txns
FROM transactions t JOIN products p USING(product_id) GROUP BY 1 ORDER BY sales DESC;
-- Monthly seasonality
SELECT strftime('%Y-%m',date) month, SUM(sales) sales FROM transactions GROUP BY 1 ORDER BY 1;
-- Store stockout rate
SELECT store_id, ROUND(100.0*AVG(stockout_flag),2) stockout_pct FROM transactions GROUP BY 1 ORDER BY 2 DESC;
