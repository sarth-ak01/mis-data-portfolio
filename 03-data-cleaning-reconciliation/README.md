# Data Cleaning & Reconciliation Automation (Python)

**Personal portfolio project by Sarthak Kashyap — synthetic data.**

## Problem
Invoice exports arrive messy: duplicate rows, blank vendors, amounts like `₹12,500`, three different date formats, inconsistent capitalisation. Finance then has to reconcile books against the bank statement manually.

## What the script does (`clean_and_reconcile.py`, pandas)
1. Trims/normalises text and vendor names
2. Parses currency strings to numbers, mixed date formats to dates
3. Removes exact duplicates and duplicate invoice numbers
4. Flags rows with missing vendor/amount or bad dates instead of silently dropping them
5. Reconciles cleaned invoices vs bank statement into: **Matched / Amount mismatch / In books not in bank / In bank not in books**

## Results on synthetic data
- Input 215 messy rows → 15 duplicates removed → 200 clean rows, 18 rows flagged with data issues
- Reconciliation: 50 matched, 5 amount mismatches, 2 bank-only entries, 145 book entries not yet in bank (pending/overdue)

## Files
- `data/messy_invoices_synthetic.csv`, `data/bank_statement_synthetic.csv`
- `output/cleaned_invoices.csv`, `output/reconciliation_exceptions.csv`, `output/reconciliation_summary.csv`, `output/reconciliation_report.md`
- Run: `python clean_and_reconcile.py`

## Resume bullet
> Automated invoice data cleaning and bank reconciliation in Python (pandas): deduplication, currency/date parsing, data-quality flags and exception reporting (matched / mismatch / unmatched) on a 215-row synthetic dataset.
