# SQL Business Reporting

**Personal portfolio project by Sarthak Kashyap — synthetic data.**

## What it does
A small business database (customers, products, orders, payments — 300 orders, 234 payments) with 18 reporting queries an MIS/Data Analyst runs for management: monthly sales, region/category performance, top customers, collections vs sales, outstanding by customer, month-on-month growth.

## SQL concepts covered
`JOIN` / `LEFT JOIN`, `GROUP BY`, `HAVING`, aggregate functions, `CASE`, subqueries, **CTEs**, **window functions** (`LAG`, `RANK`, running total), date grouping, anti-join (orders with no payment).

## Files
- `sql/00_schema.sql`, `sql/00_seed_data.sql` — schema + synthetic seed data
- `sql/01_*.sql` … `sql/18_*.sql` — one query per file; `sql/all_queries.sql` — all together
- `data/business_reporting.db` — ready SQLite database
- `data/sample_outputs.md` — sample results
- `run_queries.py` — run every query: `python run_queries.py`

Queries use standard SQL; `strftime` is SQLite syntax (use `DATE_FORMAT`/`TO_CHAR` in MySQL/Postgres).

## Resume bullet
> Designed a SQL business-reporting database (4 tables, 300 orders) and wrote 18 analytical queries covering joins, GROUP BY/HAVING, CTEs and window functions for sales, collections and outstanding reporting.
