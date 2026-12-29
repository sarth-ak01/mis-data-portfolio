"""MIS Sales & Collections analysis (synthetic data).
Run: python analysis.py  -> prints KPIs, regenerates charts."""
import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
df = pd.read_csv("data/sales_collections_synthetic.csv", parse_dates=["month"])
print("Total sales ₹{:,} | Achievement {:.1f}% | Collection {:.1f}% | Outstanding ₹{:,}".format(
    df.sales_inr.sum(), df.sales_inr.sum()/df.target_inr.sum()*100,
    df.collections_inr.sum()/df.sales_inr.sum()*100, df.outstanding_inr.sum()))
print(df.groupby("region")[["sales_inr","target_inr","collections_inr"]].sum())
monthly = df.groupby("month")[["sales_inr","target_inr","collections_inr"]].sum()/100000
monthly.plot(kind="bar", figsize=(11,5), title="Monthly Sales vs Target vs Collections (₹ lakh)")
plt.tight_layout(); plt.savefig("charts/monthly_sales_target_collections.png", dpi=150)
