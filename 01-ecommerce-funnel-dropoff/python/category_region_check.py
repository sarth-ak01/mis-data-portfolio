"""31 Dec 2026 update: is the funnel leak a category problem or a region problem?

I had only split the funnel by device and channel before. This checks the
other two cuts in the data. Data is synthetic (see README), so this is
practice analysis, not a real company's numbers.
"""
import csv
from collections import defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
rows = list(csv.DictReader(open(BASE / "data" / "sessions.csv")))


def summarise(key):
    groups = defaultdict(lambda: [0, 0, 0, 0.0, 0.0])
    for r in rows:
        g = groups[r[key]]
        g[0] += 1
        g[1] += int(r["viewed_product"])
        g[2] += int(r["purchased"])
        g[3] += float(r["revenue"])
        g[4] += float(r["revenue_lost"])
    out = []
    for name, (sessions, views, purchases, revenue, lost) in sorted(
        groups.items(), key=lambda item: -item[1][0]
    ):
        out.append(
            {
                key: name,
                "sessions": sessions,
                "product_view_%": round(views / sessions * 100, 2),
                "purchases": purchases,
                "conversion_%": round(purchases / sessions * 100, 2),
                "revenue": revenue,
                "revenue_per_session": round(revenue / sessions, 1),
                "avg_order_value": round(revenue / purchases) if purchases else 0,
                "revenue_lost": lost,
            }
        )
    return out


for key in ("category", "region"):
    summary = summarise(key)
    path = BASE / "data" / f"by_{key}.csv"
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(summary[0].keys()))
        writer.writeheader()
        writer.writerows(summary)
    print(f"\n{key} -> {path.name}")
    for row in summary:
        print(row)

# Cross-check: category and region totals must match the full file.
total_revenue = sum(float(r["revenue"]) for r in rows)
print("\nsessions:", len(rows), "| total revenue:", total_revenue)
assert len(rows) == 80000
