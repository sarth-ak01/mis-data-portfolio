-- SQL Business Reporting: schema (SQLite / standard SQL)
CREATE TABLE customers(customer_id INTEGER PRIMARY KEY, customer_name TEXT, region TEXT, channel TEXT);
CREATE TABLE products(product_id INTEGER PRIMARY KEY, product_name TEXT, category TEXT, unit_price_inr INTEGER);
CREATE TABLE orders(order_id INTEGER PRIMARY KEY, customer_id INTEGER REFERENCES customers, product_id INTEGER REFERENCES products,
  order_date DATE, quantity INTEGER, amount_inr INTEGER, status TEXT);
CREATE TABLE payments(payment_id INTEGER PRIMARY KEY, order_id INTEGER REFERENCES orders, payment_date DATE, amount_inr INTEGER, method TEXT);
