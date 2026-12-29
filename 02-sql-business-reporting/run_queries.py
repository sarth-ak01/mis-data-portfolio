"""Run all SQL queries against the SQLite DB. Usage: python run_queries.py"""
import sqlite3, glob
con=sqlite3.connect("data/business_reporting.db")
for f in sorted(glob.glob("sql/[0-9]*.sql")):
    if "schema" in f or "seed" in f: continue
    print("\n==",f); cur=con.execute(open(f).read())
    print([d[0] for d in cur.description]); [print(r) for r in cur.fetchmany(5)]
