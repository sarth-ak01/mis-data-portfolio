-- 01_total_sales
SELECT SUM(amount_inr) AS total_sales FROM orders WHERE status='Completed';

-- 02_monthly_sales
SELECT strftime('%Y-%m',order_date) month, SUM(amount_inr) sales, COUNT(*) orders FROM orders WHERE status='Completed' GROUP BY month ORDER BY month;

-- 03_region_sales_join
SELECT c.region, SUM(o.amount_inr) sales FROM orders o JOIN customers c ON c.customer_id=o.customer_id WHERE o.status='Completed' GROUP BY c.region ORDER BY sales DESC;

-- 04_top_customers
SELECT c.customer_name, SUM(o.amount_inr) sales FROM orders o JOIN customers c ON c.customer_id=o.customer_id WHERE o.status='Completed' GROUP BY c.customer_name ORDER BY sales DESC LIMIT 10;

-- 05_category_sales
SELECT p.category, SUM(o.amount_inr) sales, SUM(o.quantity) units FROM orders o JOIN products p ON p.product_id=o.product_id WHERE o.status='Completed' GROUP BY p.category ORDER BY sales DESC;

-- 06_pending_orders
SELECT * FROM orders WHERE status='Pending' ORDER BY amount_inr DESC;

-- 07_avg_order_value
SELECT ROUND(AVG(amount_inr),0) avg_order_value FROM orders WHERE status='Completed';

-- 08_customers_above_500k_having
SELECT c.customer_name, SUM(o.amount_inr) sales FROM orders o JOIN customers c ON c.customer_id=o.customer_id GROUP BY c.customer_name HAVING SUM(o.amount_inr)>500000 ORDER BY sales DESC;

-- 09_collections_vs_sales
SELECT SUM(o.amount_inr) sales, SUM(p.amount_inr) collections FROM orders o LEFT JOIN payments p ON p.order_id=o.order_id WHERE o.status='Completed';

-- 10_outstanding_by_customer
SELECT c.customer_name, SUM(o.amount_inr)-COALESCE(SUM(p.amount_inr),0) outstanding FROM orders o JOIN customers c ON c.customer_id=o.customer_id LEFT JOIN payments p ON p.order_id=o.order_id WHERE o.status='Completed' GROUP BY c.customer_name HAVING outstanding>0 ORDER BY outstanding DESC;

-- 11_payment_method_mix
SELECT method, COUNT(*) payments, SUM(amount_inr) amount FROM payments GROUP BY method ORDER BY amount DESC;

-- 12_cte_monthly_growth
WITH m AS (SELECT strftime('%Y-%m',order_date) month, SUM(amount_inr) sales FROM orders WHERE status='Completed' GROUP BY month) SELECT month,sales,LAG(sales) OVER(ORDER BY month) prev_month, ROUND((sales-LAG(sales) OVER(ORDER BY month))*100.0/LAG(sales) OVER(ORDER BY month),1) growth_pct FROM m;

-- 13_window_rank_customers
SELECT customer_name,sales,RANK() OVER(ORDER BY sales DESC) rnk FROM (SELECT c.customer_name,SUM(o.amount_inr) sales FROM orders o JOIN customers c ON c.customer_id=o.customer_id WHERE o.status='Completed' GROUP BY c.customer_name);

-- 14_running_total
SELECT order_date,amount_inr,SUM(amount_inr) OVER(ORDER BY order_date,order_id) running_sales FROM orders WHERE status='Completed' ORDER BY order_date LIMIT 20;

-- 15_channel_performance
SELECT c.channel,COUNT(DISTINCT o.customer_id) customers,COUNT(*) orders,SUM(o.amount_inr) sales FROM orders o JOIN customers c ON c.customer_id=o.customer_id WHERE o.status='Completed' GROUP BY c.channel ORDER BY sales DESC;

-- 16_no_payment_orders
SELECT o.* FROM orders o LEFT JOIN payments p ON p.order_id=o.order_id WHERE o.status='Completed' AND p.payment_id IS NULL;

-- 17_repeat_customers
SELECT customer_id,COUNT(*) orders FROM orders GROUP BY customer_id HAVING COUNT(*)>5 ORDER BY orders DESC;

-- 18_case_order_band
SELECT CASE WHEN amount_inr>=80000 THEN 'Large' WHEN amount_inr>=30000 THEN 'Medium' ELSE 'Small' END band,COUNT(*) orders,SUM(amount_inr) sales FROM orders WHERE status='Completed' GROUP BY band;

