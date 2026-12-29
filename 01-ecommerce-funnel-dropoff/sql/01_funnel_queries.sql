-- Schema (PostgreSQL/SQLite compatible types)
CREATE TABLE sessions(session_id INT, date DATE, channel TEXT, device TEXT, region TEXT, category TEXT,
  viewed_product INT, added_to_cart INT, started_checkout INT, payment_attempted INT, purchased INT,
  cart_value NUMERIC, revenue NUMERIC, revenue_lost NUMERIC);
-- Funnel conversion
SELECT COUNT(*) sessions, SUM(viewed_product) product_views, SUM(added_to_cart) carts,
  SUM(started_checkout) checkouts, SUM(payment_attempted) payments, SUM(purchased) purchases,
  ROUND(100.0*SUM(purchased)/COUNT(*),2) conversion_pct, SUM(revenue_lost) revenue_lost
FROM sessions;
-- Channel quality with window share
SELECT channel, COUNT(*) sessions, SUM(purchased) purchases,
  ROUND(100.0*SUM(purchased)/COUNT(*),2) conversion_pct,
  ROUND(100.0*SUM(revenue)/SUM(SUM(revenue)) OVER (),2) revenue_share_pct
FROM sessions GROUP BY channel ORDER BY conversion_pct DESC;
-- Device x channel drop-off
SELECT device, channel, COUNT(*) sessions,
  ROUND(100.0*SUM(added_to_cart)/NULLIF(SUM(viewed_product),0),2) view_to_cart_pct,
  ROUND(100.0*SUM(purchased)/NULLIF(SUM(started_checkout),0),2) checkout_to_purchase_pct
FROM sessions GROUP BY device, channel ORDER BY sessions DESC;
