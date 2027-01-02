"""ABC-XYZ check, added 2 Jan 2027.

Question I wanted to answer: do the A-class SKUs (the ones that bring
most of the sales) also have the most unstable weekly demand? If yes,
they need their own forecast and extra safety stock. If no, I am
wasting effort treating them differently on quantity.

ABC = share of sales value (A up to ~70%, B next ~20%, C rest).
XYZ = how much weekly units jump around, measured as CV
(standard deviation / mean of weekly units, zero-filled weeks).
Usual cut-offs: X below 0.5, Y 0.5-1.0, Z above 1.0.

Data is synthetic practice data, transactions basis only.
Run from the project folder:  python3 python/abc_xyz_check.py
It rewrites data/abc_xyz.csv and prints the numbers used in README.
"""
import os

import numpy as np
import pandas as pd

BASE = os.path.join(os.path.dirname(__file__), "..", "data")

txn = pd.read_csv(os.path.join(BASE, "transactions.csv"), parse_dates=["date"])
products = pd.read_csv(os.path.join(BASE, "products.csv"))

# Weekly units per SKU. Weeks with no sale must count as 0, otherwise
# a slow SKU looks steadier than it really is.
txn["week"] = txn["date"].dt.to_period("W").apply(lambda r: r.start_time)
weekly = txn.groupby(["product_id", "week"])["qty"].sum().unstack(fill_value=0)

sku = txn.groupby("product_id").agg(
    category=("category", "first"),
    sales=("sales", "sum"),
    units=("qty", "sum"),
    margin=("margin", "sum"),
).join(products.set_index("product_id")[["unit_price"]])

sku["mean_weekly_units"] = weekly.mean(axis=1)
sku["sd_weekly_units"] = weekly.std(axis=1, ddof=1)
sku["cv"] = sku["sd_weekly_units"] / sku["mean_weekly_units"]

sku = sku.sort_values("sales", ascending=False)
share_before = (sku["sales"].cumsum() - sku["sales"]) / sku["sales"].sum()
sku["abc"] = np.select([share_before < 0.70, share_before < 0.90], ["A", "B"], "C")
sku["xyz"] = pd.cut(sku["cv"], [-1, 0.5, 1.0, 99], labels=["X", "Y", "Z"])

out = sku.reset_index().round(
    {"sales": 0, "margin": 0, "mean_weekly_units": 2,
     "sd_weekly_units": 2, "cv": 3}
)
out.to_csv(os.path.join(BASE, "abc_xyz.csv"), index=False)

print(f"SKUs: {len(sku)}   weeks per SKU: {weekly.shape[1]}")
print(f"corr(sales, unit price) = {sku['sales'].corr(sku['unit_price']):.3f}")
print(f"corr(sales, units)      = {sku['sales'].corr(sku['units']):.3f}")
print(f"CV across SKUs: median {sku['cv'].median():.3f}, "
      f"range {sku['cv'].min():.3f}-{sku['cv'].max():.3f}")
for cls, part in sku.groupby("abc"):
    print(
        f"{cls}: {len(part)} SKUs, {part['sales'].sum() / sku['sales'].sum():.1%} of sales, "
        f"{part['units'].sum() / sku['units'].sum():.1%} of units, "
        f"median price Rs{part['unit_price'].median():,.0f}, "
        f"median units {part['units'].median():,.0f}, "
        f"median CV {part['cv'].median():.3f}"
    )
print(sku.groupby(["abc", "xyz"], observed=True).size().to_string())
print("Only non-X SKU:")
print(sku[sku["xyz"] != "X"][["category", "sales", "units", "cv"]].to_string())
