"""Data Cleaning & Reconciliation Automation (synthetic data).

Cleans a messy invoice file (duplicates, blanks, mixed date formats,
currency strings, inconsistent vendor names) and reconciles it against
a bank statement. Outputs cleaned data + an exception report.

Run:  python clean_and_reconcile.py
"""
import pandas as pd
import re

messy = pd.read_csv("data/messy_invoices_synthetic.csv", dtype=str)
bank = pd.read_csv("data/bank_statement_synthetic.csv")
report = {"input_rows": len(messy)}

df = messy.copy()
# 1. Trim + normalise text
for c in ["invoice_no", "vendor", "status"]:
    df[c] = df[c].astype(str).str.strip().replace({"nan": None, "None": None})
df["vendor"] = df["vendor"].str.title()
df["status"] = df["status"].str.title()
# 2. Parse amounts: "₹12,500" -> 12500
df["amount_inr"] = (df["amount_inr"].astype(str)
                    .str.replace(r"[₹,]", "", regex=True)
                    .replace({"nan": None, "None": None}))
df["amount_inr"] = pd.to_numeric(df["amount_inr"], errors="coerce")
# 3. Parse mixed date formats
df["invoice_date"] = pd.to_datetime(df["invoice_date"], format="mixed", errors="coerce")
# 4. Drop exact duplicates + duplicate invoice numbers (keep first)
before = len(df)
df = df.drop_duplicates().drop_duplicates(subset=["invoice_no"], keep="first")
report["duplicate_rows_removed"] = before - len(df)
# 5. Flag rows with missing vendor / amount / date (kept, but listed)
df["data_issue"] = ""
df.loc[df["vendor"].isna(), "data_issue"] += "missing_vendor;"
df.loc[df["amount_inr"].isna(), "data_issue"] += "missing_amount;"
df.loc[df["invoice_date"].isna(), "data_issue"] += "bad_date;"
report["rows_with_issues"] = int((df["data_issue"] != "").sum())
report["clean_rows"] = len(df)

df = df.sort_values("invoice_no")
df.to_csv("output/cleaned_invoices.csv", index=False)

# 6. Reconcile cleaned invoices vs bank statement
merged = df.merge(bank, on="invoice_no", how="outer", indicator=True)
merged["difference_inr"] = merged["bank_amount_inr"] - merged["amount_inr"]
def classify(r):
    if r["_merge"] == "left_only":
        return "In books, not in bank"
    if r["_merge"] == "right_only":
        return "In bank, not in books"
    if pd.notna(r["difference_inr"]) and r["difference_inr"] != 0:
        return "Amount mismatch"
    return "Matched"
merged["recon_status"] = merged.apply(classify, axis=1)
exceptions = merged[merged["recon_status"] != "Matched"]
exceptions.to_csv("output/reconciliation_exceptions.csv", index=False)
summary = merged["recon_status"].value_counts().rename_axis("status").reset_index(name="count")
summary.to_csv("output/reconciliation_summary.csv", index=False)
report.update(summary.set_index("status")["count"].to_dict())

with open("output/reconciliation_report.md", "w") as f:
    f.write("# Reconciliation Report (Synthetic Data)\n\n")
    for k, v in report.items():
        f.write(f"- **{k}**: {v}\n")
    f.write("\nExceptions are listed in `reconciliation_exceptions.csv` "
            "for follow-up with vendors / bank.\n")
print(report)
