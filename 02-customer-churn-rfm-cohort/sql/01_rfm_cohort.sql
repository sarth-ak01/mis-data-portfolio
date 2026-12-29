-- RFM with NTILE window functions
WITH agg AS (
  SELECT customer_id, MAX(order_date) last_order, COUNT(*) frequency, SUM(amount) monetary
  FROM transactions GROUP BY customer_id),
scored AS (
  SELECT *, NTILE(5) OVER (ORDER BY last_order ASC) r_score,
    NTILE(5) OVER (ORDER BY frequency ASC) f_score,
    NTILE(5) OVER (ORDER BY monetary ASC) m_score FROM agg)
SELECT * FROM scored;
-- Cohort retention
WITH firsts AS (SELECT customer_id, DATE_TRUNC('month',MIN(order_date)) cohort FROM transactions GROUP BY 1)
SELECT cohort,
  (DATE_PART('year',t.order_date)-DATE_PART('year',cohort))*12
  + DATE_PART('month',t.order_date)-DATE_PART('month',cohort) month_index,
  COUNT(DISTINCT t.customer_id) active_customers
FROM transactions t JOIN firsts f USING(customer_id) GROUP BY 1,2 ORDER BY 1,2;
