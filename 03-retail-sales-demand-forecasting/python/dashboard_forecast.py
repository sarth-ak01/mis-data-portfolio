"""Recompute every number shown on the Retail Sales Forecasting dashboard.

Data is synthetic practice data created by Sarthak Kashyap (90,000 transactions,
25 stores, 120 products, 1 Jan 2024 - 31 Dec 2025). It is not any real
company's data.

Two sales bases exist in the source files and are kept separate everywhere:
  * transactions.csv  -> store / category / SKU decisions
  * daily_sales.csv   -> the chain daily series the forecast was tested on
Margin rupees, transaction counts and stockout counts agree between the two
files; only the sales column differs. This script prints both bases so the
gap is visible instead of hidden.

Run from the project root:  python python/dashboard_forecast.py
"""
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


def load():
    txn = pd.read_csv(DATA / "transactions.csv", parse_dates=["date"])
    daily = pd.read_csv(DATA / "daily_sales.csv", parse_dates=["date"])
    hold = pd.read_csv(DATA / "forecast_holdout.csv", parse_dates=["date"])
    stores = pd.read_csv(DATA / "stores.csv")
    products = pd.read_csv(DATA / "products.csv")
    return txn, daily, hold, stores, products


def main():
    txn, daily, hold, stores, products = load()
    out = {}

    # ---- scale / coverage -------------------------------------------------
    out["transactions"] = int(len(txn))
    out["stores"] = int(txn.store_id.nunique())
    out["products"] = int(txn.product_id.nunique())
    out["date_min"] = str(txn.date.min().date())
    out["date_max"] = str(txn.date.max().date())
    out["days"] = int(daily.shape[0])

    # ---- the two sales bases (reconciliation) -----------------------------
    out["txn_sales_cr"] = round(txn.sales.sum() / 1e7, 2)
    out["daily_sales_cr"] = round(daily.sales.sum() / 1e7, 2)
    out["txn_margin_cr"] = round(txn.margin.sum() / 1e7, 2)
    out["daily_margin_cr"] = round(daily.margin.sum() / 1e7, 2)
    out["txn_margin_pct"] = round(100 * txn.margin.sum() / txn.sales.sum(), 1)
    out["daily_margin_pct"] = round(100 * daily.margin.sum() / daily.sales.sum(), 1)
    out["daily_vs_txn_sales_pct"] = round(
        100 * (daily.sales.sum() / txn.sales.sum() - 1), 1)
    out["stockout_flags"] = int(txn.stockout_flag.sum())
    out["stockout_pct"] = round(100 * txn.stockout_flag.mean(), 2)
    out["avg_txn_value"] = round(txn.sales.mean())

    # ---- store league (transactions basis) --------------------------------
    league = (txn.groupby("store_id")
              .agg(sales=("sales", "sum"), margin=("margin", "sum"),
                   txns=("txn_id", "count"), stockouts=("stockout_flag", "sum"))
              .reset_index())
    league["margin_pct"] = 100 * league.margin / league.sales
    league["stockout_pct"] = 100 * league.stockouts / league.txns
    league["avg_txn"] = league.sales / league.txns
    league["share_pct"] = 100 * league.sales / league.sales.sum()
    league = league.merge(stores, on="store_id").sort_values(
        "sales", ascending=False).reset_index(drop=True)
    out["top_store"] = league.iloc[0].to_dict()
    out["bottom_store"] = league.iloc[-1].to_dict()
    out["top_bottom_ratio"] = round(league.sales.max() / league.sales.min(), 2)
    out["top5_share_pct"] = round(league.head(5).share_pct.sum(), 1)
    out["bottom5_share_pct"] = round(league.tail(5).share_pct.sum(), 1)
    out["league"] = league.round(2).to_dict("records")

    # ---- regions / zones (labels are randomly paired in the synthetic set) -
    region = (txn.groupby("region")
              .agg(sales=("sales", "sum"), txns=("txn_id", "count"),
                   stockouts=("stockout_flag", "sum"),
                   stores=("store_id", "nunique")).reset_index())
    region["sales_per_store_cr"] = region.sales / region.stores / 1e7
    region["stockout_pct"] = 100 * region.stockouts / region.txns
    out["regions"] = region.round(3).to_dict("records")

    # ---- categories --------------------------------------------------------
    cat = (txn.groupby("category")
           .agg(sales=("sales", "sum"), margin=("margin", "sum"),
                units=("qty", "sum")).reset_index())
    cat["share_pct"] = 100 * cat.sales / cat.sales.sum()
    cat["margin_pct"] = 100 * cat.margin / cat.sales
    out["categories"] = (cat.sort_values("sales", ascending=False)
                         .round(2).to_dict("records"))

    # ---- SKU concentration -------------------------------------------------
    sku = txn.groupby("product_id").agg(
        sales=("sales", "sum"), units=("qty", "sum")).reset_index()
    sku = sku.merge(products, on="product_id").sort_values(
        "sales", ascending=False).reset_index(drop=True)
    sku["cum_share_pct"] = 100 * sku.sales.cumsum() / sku.sales.sum()
    out["top20_sku_sales_share_pct"] = round(sku.head(20).sales.sum()
                                             / sku.sales.sum() * 100, 1)
    out["top20_sku_unit_share_pct"] = round(sku.head(20).units.sum()
                                            / sku.units.sum() * 100, 1)
    out["skus_for_half_sales"] = int((sku.cum_share_pct < 50).sum() + 1)
    top = sku.iloc[0]
    out["top_sku"] = {"product_id": int(top.product_id),
                      "category": top.category,
                      "unit_price": float(top.unit_price),
                      "sales_share_pct": round(100 * top.sales / sku.sales.sum(), 1),
                      "units_per_day": round(top.units / out["days"], 1)}

    # ---- discount ladder ---------------------------------------------------
    disc = (txn.groupby("discount_pct")
            .agg(sales=("sales", "sum"), margin=("margin", "sum"),
                 units_per_txn=("qty", "mean"), txns=("txn_id", "count"))
            .reset_index())
    disc["margin_pct"] = 100 * disc.margin / disc.sales
    out["discount_ladder"] = disc.round(2).to_dict("records")

    # ---- forecast holdout (daily basis, last 90 days, never trained on) ----
    hold = hold.sort_values("date").reset_index(drop=True)
    err_pct = (hold.sales - hold.forecast).abs() / hold.sales * 100
    out["holdout_start"] = str(hold.date.min().date())
    out["holdout_end"] = str(hold.date.max().date())
    out["holdout_days"] = int(len(hold))
    out["mape_daily_pct"] = round(err_pct.mean(), 2)
    out["mae_per_day"] = round((hold.sales - hold.forecast).abs().mean())
    out["median_abs_err_pct"] = round(err_pct.median(), 1)
    # bias as the mean signed daily percentage error (forecast ran high);
    # the total-sales gap over the holdout is smaller, shown alongside.
    out["bias_pct"] = round(((hold.sales - hold.forecast) / hold.sales
                             * 100).mean(), 2)
    out["bias_total_pct"] = round(100 * (hold.sales.sum() - hold.forecast.sum())
                                  / hold.sales.sum(), 2)
    out["avg_actual_holdout"] = round(hold.sales.mean())
    out["avg_forecast_holdout"] = round(hold.forecast.mean())
    out["within_10_pct"] = round(100 * (err_pct <= 10).mean(), 1)
    out["within_20_pct"] = round(100 * (err_pct <= 20).mean(), 1)
    worst = hold.loc[err_pct.idxmax()]
    out["worst_day"] = {"date": str(worst.date.date()),
                        "actual": float(worst.sales),
                        "forecast": float(worst.forecast),
                        "err_pct": round(float(err_pct.max()), 1)}
    # weekly MAPE over complete ISO calendar weeks (Mon-Sun) in the holdout
    weekly = hold.copy()
    weekly["block"] = weekly.date.dt.strftime("%G-%V")
    wk = weekly.groupby("block").agg(sales=("sales", "sum"),
                                     forecast=("forecast", "sum"),
                                     n=("date", "count"))
    wk = wk[wk.n == 7]
    out["weekly_blocks"] = int(len(wk))
    out["mape_weekly_pct"] = round(
        ((wk.sales - wk.forecast).abs() / wk.sales * 100).mean(), 1)
    # naive baselines scored on the same holdout days, from the daily series
    series = daily.set_index("date").sales
    naive_week, naive_28 = [], []
    for _, row in hold.iterrows():
        prev_week = series.get(row.date - pd.Timedelta(days=7))
        trailing = series.loc[:row.date - pd.Timedelta(days=1)].tail(28)
        if pd.notna(prev_week):
            naive_week.append(abs(row.sales - prev_week) / row.sales * 100)
        if len(trailing) == 28:
            naive_28.append(abs(row.sales - trailing.mean()) / row.sales * 100)
    out["naive_same_weekday_mape_pct"] = round(pd.Series(naive_week).mean(), 1)
    out["naive_trailing28_mape_pct"] = round(pd.Series(naive_28).mean(), 1)
    # weekday predictability inside the holdout
    hold_wd = hold.assign(err=err_pct, weekday=hold.date.dt.day_name())
    out["weekday_mape"] = (hold_wd.groupby("weekday").err.mean()
                           .round(1).to_dict())

    print(json.dumps(out, indent=1, default=str))
    return out


if __name__ == "__main__":
    main()
