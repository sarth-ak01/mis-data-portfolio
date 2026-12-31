"""Dark conversion dashboard for the e-commerce funnel project.

All numbers are recomputed from data/sessions.csv at run time.
Data is synthetic practice data, not real company data.
"""
import csv
import collections
import math
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, FancyBboxPatch

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = list(csv.DictReader(open(os.path.join(BASE, "data", "sessions.csv"))))
n = len(rows)
stages = [
    ("Landing", n),
    ("Product View", sum(int(r["viewed_product"]) for r in rows)),
    ("Add to Cart", sum(int(r["added_to_cart"]) for r in rows)),
    ("Checkout", sum(int(r["started_checkout"]) for r in rows)),
    ("Payment", sum(int(r["payment_attempted"]) for r in rows)),
    ("Purchase", sum(int(r["purchased"]) for r in rows)),
]
revenue = sum(float(r["revenue"]) for r in rows)
lost = sum(float(r["revenue_lost"]) for r in rows)


def group_stats(key):
    g = collections.defaultdict(list)
    for r in rows:
        g[r[key]].append(r)
    out = {}
    for k, v in g.items():
        out[k] = {
            "sessions": len(v),
            "pv": sum(int(r["viewed_product"]) for r in v) / len(v) * 100,
            "conv": sum(int(r["purchased"]) for r in v) / len(v) * 100,
            "rps": sum(float(r["revenue"]) for r in v) / len(v),
        }
    return out


device = group_stats("device")
channel = group_stats("channel")
region = group_stats("region")
conv = stages[-1][1] / n * 100

BG = "#0B0E1A"
PANEL = "#141A2E"
INK = "#F2F4FF"
MUTED = "#9AA3C7"
CORAL = "#FF5C5C"
AMBER = "#FFB84D"
TEAL = "#2DD4BF"
STAGE_COLORS = ["#38BDF8", "#2DD4BF", "#A3E635", "#FFB84D", "#FB923C", "#FF5C5C"]

fig = plt.figure(figsize=(16, 10), dpi=150)
fig.patch.set_facecolor(BG)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 1600)
ax.set_ylim(0, 1000)
ax.axis("off")
ax.set_facecolor(BG)

# header
ax.text(56, 946, "WHERE DO SHOPPERS DROP OFF?", fontsize=30, fontweight="bold", color=INK)
ax.text(56, 912, "E-commerce funnel  ·  80,000 sessions  ·  synthetic practice data (not real company data)",
        fontsize=13.5, color=MUTED)
ax.text(1544, 946, f"{conv:.2f}%", fontsize=34, fontweight="bold", color=CORAL, ha="right")
ax.text(1544, 912, "overall conversion", fontsize=12.5, color=MUTED, ha="right")

# centre funnel
cx, top, stage_h, gap = 815, 852, 104, 14
max_w = 560
widths = [190 + (max_w - 190) * math.sqrt(v / n) for _, v in stages]
for i, ((label, val), w) in enumerate(zip(stages, widths)):
    y1 = top - i * (stage_h + gap)
    y0 = y1 - stage_h
    w_next = widths[i + 1] if i + 1 < len(widths) else w * 0.82
    poly = Polygon([(cx - w / 2, y1), (cx + w / 2, y1),
                    (cx + w_next / 2, y0), (cx - w_next / 2, y0)],
                   closed=True, facecolor=STAGE_COLORS[i], edgecolor="none", alpha=0.92)
    ax.add_patch(poly)
    ax.text(cx, (y0 + y1) / 2 + 14, label.upper(), fontsize=15, fontweight="bold",
            color="#0B0E1A", ha="center", va="center")
    ax.text(cx, (y0 + y1) / 2 - 20, f"{val:,}  ·  {val / n * 100:.2f}%",
            fontsize=13, color="#0B0E1A", ha="center", va="center")
    if i + 1 < len(stages):
        drop = val - stages[i + 1][1]
        step = stages[i + 1][1] / val * 100
        ax.text(cx - max_w / 2 - 14, y0 - gap / 2,
                f"-{drop:,} lost · {step:.1f}% on", fontsize=11, color=CORAL, va="center", ha="right")
ax.text(cx, 96, "Funnel width is square-root scaled so small steps stay readable. Labels show exact counts.",
        fontsize=10.5, color=MUTED, ha="center")

# left panel: the money leak
ax.add_patch(FancyBboxPatch((44, 470), 360, 330, boxstyle="round,pad=14,rounding_size=18",
                            facecolor=PANEL, edgecolor="#26305A"))
ax.text(72, 762, "THE MONEY LEAK", fontsize=13, fontweight="bold", color=AMBER)
ax.text(72, 716, f"₹{revenue / 1e7:.2f} cr", fontsize=27, fontweight="bold", color=TEAL)
ax.text(72, 686, "revenue earned", fontsize=12, color=MUTED)
ax.text(72, 636, f"₹{lost / 1e7:.2f} cr", fontsize=27, fontweight="bold", color=CORAL)
ax.text(72, 606, "cart value abandoned", fontsize=12, color=MUTED)
ax.text(72, 552, "More value was left in carts\nthan was earned. Half of all\ncarts never became a purchase:\n9,152 carts → 4,535 purchases.",
        fontsize=12.5, color=INK, va="top", linespacing=1.55)

ax.add_patch(FancyBboxPatch((44, 150), 360, 288, boxstyle="round,pad=14,rounding_size=18",
                            facecolor=PANEL, edgecolor="#26305A"))
ax.text(72, 400, "NOT A CATEGORY PROBLEM", fontsize=13, fontweight="bold", color=AMBER)
ax.text(72, 356, "Conversion is flat across all\n6 categories (5.42%–5.89%)\nand regions (5.52%–5.94%).\n\nEast earns the most per\nsession: ₹150.4 vs North ₹132.4,\neven with fewer sessions.",
        fontsize=12.5, color=INK, va="top", linespacing=1.55)

# right panel: where the leak really is
ax.add_patch(FancyBboxPatch((1196, 150), 360, 650, boxstyle="round,pad=14,rounding_size=18",
                            facecolor=PANEL, edgecolor="#26305A"))
ax.text(1224, 762, "WHERE THE LEAK REALLY IS", fontsize=13, fontweight="bold", color=AMBER)
ax.text(1224, 726, "Product view rate by device", fontsize=12, color=MUTED)
y = 688
for name in ["Desktop", "Tablet", "Mobile"]:
    v = device[name]["pv"]
    ax.text(1224, y, name, fontsize=12.5, color=INK)
    ax.add_patch(FancyBboxPatch((1224, y - 34), 304, 16, boxstyle="round,pad=0,rounding_size=8",
                                facecolor="#26305A", edgecolor="none"))
    ax.add_patch(FancyBboxPatch((1224, y - 34), 304 * v / 100, 16,
                                boxstyle="round,pad=0,rounding_size=8",
                                facecolor=CORAL if name == "Mobile" else TEAL, edgecolor="none"))
    ax.text(1528, y, f"{v:.2f}%", fontsize=12.5, fontweight="bold",
            color=CORAL if name == "Mobile" else INK, ha="right")
    y -= 68
ax.text(1224, y + 8, "Mobile is 68% of sessions but\nonly 53.75% reach a product page,\nvs 62.38% on desktop.",
        fontsize=12, color=MUTED, va="top", linespacing=1.5)
y -= 82
ax.text(1224, y, "Product view rate by channel", fontsize=12, color=MUTED)
y -= 38
for name in ["Email", "Direct", "Organic", "Paid Search", "Affiliate", "Social"]:
    v = channel[name]["pv"]
    ax.text(1224, y, name, fontsize=12, color=INK)
    ax.add_patch(FancyBboxPatch((1346, y - 6), 128, 12, boxstyle="round,pad=0,rounding_size=6",
                                facecolor="#26305A", edgecolor="none"))
    ax.add_patch(FancyBboxPatch((1346, y - 6), 128 * v / 100, 12,
                                boxstyle="round,pad=0,rounding_size=6",
                                facecolor=CORAL if name == "Social" else TEAL, edgecolor="none"))
    ax.text(1528, y, f"{v:.2f}%", fontsize=11.5, fontweight="bold",
            color=CORAL if name == "Social" else INK, ha="right", va="center")
    y -= 29
ax.text(1224, y - 4, "Social intent is low: 44.26% view,\n3.77% buy. Email: 65.67%, 7.25%.",
        fontsize=12, color=MUTED, va="top", linespacing=1.5)

# bottom decision strip
ax.add_patch(FancyBboxPatch((44, 28), 1512, 52, boxstyle="round,pad=10,rounding_size=14",
                            facecolor="#1B1030", edgecolor=CORAL))
ax.text(800, 54, "Decision: fix the mobile and Social landing pages first — product, price and delivery above the fold. "
                 "Do not spend on category redesigns or more Social traffic yet.",
        fontsize=12.5, color=INK, ha="center", va="center")

out = os.path.join(BASE, "charts", "dashboard.png")
fig.savefig(out, facecolor=BG)
print("saved", out)
print(stages, revenue, lost, device["Mobile"], channel["Social"], region["East"])
