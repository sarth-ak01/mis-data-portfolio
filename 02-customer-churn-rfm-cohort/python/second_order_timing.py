"""When does the second order actually happen? (added 1 Jan 2027)

Business question: my CRM plan nudged new customers on day 25-30 and then
handed them over. Is day 30 really when the second order happens, or am I
stopping too early?

Method note (this is the part I almost got wrong): customers whose first
order was recent have not had time to repeat yet, so counting them makes
repeat rates look worse than they are. I only use customers whose first
order was on or before 31 Dec 2024, so everyone had at least 12 months
of follow-up in the data (which ends Dec 2025).

Data is synthetic (9,000 customers, 65,485 transactions, Jan 2023-Dec 2025).
Nothing here is a real campaign result.
"""
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent.parent
CUTOFF = "2024-12-31"  # first order on/before this = 12+ months follow-up
WINDOWS = [7, 14, 21, 30, 45, 60, 90, 180, 365]


def main() -> None:
    t = pd.read_csv(BASE / "data" / "transactions.csv", parse_dates=["order_date"])
    t = t.sort_values(["customer_id", "order_date", "order_id"])
    t["order_no"] = t.groupby("customer_id").cumcount() + 1

    first = t[t.order_no == 1].set_index("customer_id")
    second = t[t.order_no == 2].set_index("customer_id")
    df = pd.DataFrame(
        {"first_date": first.order_date, "first_amount": first.amount, "region": first.region}
    )
    df["second_date"] = second.order_date
    df["total_orders"] = t.groupby("customer_id").size()
    df["gap_days"] = (df.second_date - df.first_date).dt.days

    mature = df[df.first_date <= CUTOFF].copy()
    repeaters = mature[mature.gap_days.notna()]
    print(f"Mature customers (first order <= {CUTOFF}): {len(mature):,}")
    print(f"Ever placed a 2nd order: {len(repeaters):,} ({len(repeaters)/len(mature)*100:.1f}%)")
    print(f"Median days to 2nd order: {repeaters.gap_days.median():.0f}")
    print(f"Mean days to 2nd order:   {repeaters.gap_days.mean():.1f}")

    rows = []
    for days in WINDOWS:
        n = int((mature.gap_days <= days).sum())
        rows.append(
            {
                "within_days": days,
                "customers": n,
                "pct_of_mature": round(n / len(mature) * 100, 1),
                "pct_of_repeaters": round(n / len(repeaters) * 100, 1),
            }
        )
        print(f"  within {days:>3}d: {n:,}  ({rows[-1]['pct_of_mature']}% of mature, "
              f"{rows[-1]['pct_of_repeaters']}% of repeaters)")

    # First-year value by how fast the second order came.
    # Careful: this is association, not proof that a nudge causes value.
    # Someone who repeats early simply has more of the year left to order.
    t = t.join(df[["first_date"]], on="customer_id")
    t["age_days"] = (t.order_date - t.first_date).dt.days
    first_year = t[t.age_days <= 365].groupby("customer_id").agg(
        orders_first_year=("order_id", "count"), value_first_year=("amount", "sum")
    )
    mature = mature.join(first_year)

    def bucket(gap):
        if pd.isna(gap):
            return "no 2nd order by Dec 2025"
        if gap <= 30:
            return "2nd order within 30d"
        if gap <= 90:
            return "2nd order in 31-90d"
        return "2nd order after 90d"

    mature["bucket"] = mature.gap_days.apply(bucket)
    summary = mature.groupby("bucket").agg(
        customers=("total_orders", "size"),
        avg_orders_first_year=("orders_first_year", "mean"),
        avg_value_first_year=("value_first_year", "mean"),
        median_value_first_year=("value_first_year", "median"),
    ).round(0)
    print("\nFirst-year value by second-order timing (association, not causation):")
    print(summary.to_string())

    out = BASE / "data" / "second_order_timing.csv"
    pd.DataFrame(rows).to_csv(out, index=False)
    print(f"\nWrote {out}")


if __name__ == "__main__":
    main()
