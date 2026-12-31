"""
Credit Risk & Fraud Audit dashboard (synthetic data).
Recomputes every number from ../data/loans.csv and rebuilds:
  ../charts/dashboard.png
  ../dashboard.html
  ../excel/Credit_Risk_Dashboard.xlsx

Design: white page, charcoal header, red/amber risk colours.
Headings Calibri bold, body Arial (PNG is rendered with Liberation Sans,
the metric-compatible Arial equivalent available on this machine).
Run from anywhere:  python3 python/dashboard_risk.py
"""
from pathlib import Path
import html as html_lib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import FancyBboxPatch, Rectangle
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "loans.csv")

# ---------------------------------------------------------------- recompute
N = len(df)
defaults = int(df.defaulted.sum())
default_rate = df.defaulted.mean() * 100
fraud_n = int(df.fraud_flag.sum())
fraud_rate = df.fraud_flag.mean() * 100
fraud_default_rate = df.loc[df.fraud_flag == 1, "defaulted"].mean() * 100
nonfraud_default_rate = df.loc[df.fraud_flag == 0, "defaulted"].mean() * 100
do_nothing_acc = (1 - df.defaulted.mean()) * 100

TH = 0.20
flag = df.risk_score >= TH
flagged = int(flag.sum())
tp = int((flag & (df.defaulted == 1)).sum())
fp = int((flag & (df.defaulted == 0)).sum())
fn = int((~flag & (df.defaulted == 1)).sum())
tn = int((~flag & (df.defaulted == 0)).sum())
precision = tp / flagged * 100
recall = tp / defaults * 100
accuracy_th = (tp + tn) / N * 100
flagged_share = flagged / N * 100

# credit band x EMI-burden matrix (default % and loan count per cell)
credit_labels = ["<600", "600–649", "650–699", "700–749", "750+"]
emi_labels = ["≤10%", "10–20%", "20–30%", "30–40%", ">40%"]
df["credit_band"] = pd.cut(df.credit_score, [-1, 599, 649, 699, 749, 10_000],
                           labels=credit_labels)
df["emi_band"] = pd.cut(df.emi_burden, [-0.001, 0.10, 0.20, 0.30, 0.40, 10_000],
                        labels=emi_labels, right=True)
# note: first EMI bin is ( -0.001, 0.10 ] i.e. up to and including 10%
matrix_rate = df.pivot_table(index="credit_band", columns="emi_band",
                             values="defaulted", aggfunc="mean",
                             observed=True).reindex(index=credit_labels,
                                                    columns=emi_labels) * 100
matrix_n = df.pivot_table(index="credit_band", columns="emi_band",
                          values="defaulted", aggfunc="size",
                          observed=True).reindex(index=credit_labels,
                                                 columns=emi_labels)
emi_over_100 = df[df.emi_burden > 1]
emi_over_100_n = len(emi_over_100)
emi_over_100_rate = emi_over_100.defaulted.mean() * 100

# default rate by risk-score band
score_labels = ["<0.05", "0.05–<0.10", "0.10–<0.20", "0.20–<0.30",
                "0.30–<0.40", "0.40+"]
df["score_band"] = pd.cut(df.risk_score,
                          [-0.001, 0.05, 0.10, 0.20, 0.30, 0.40, 1.001],
                          labels=score_labels, right=False)
score_grp = df.groupby("score_band", observed=True).agg(
    n=("defaulted", "size"), d=("defaulted", "sum"), rate=("defaulted", "mean"))
score_grp["rate"] *= 100

# credit band summary
credit_grp = df.groupby("credit_band", observed=True).agg(
    n=("defaulted", "size"), d=("defaulted", "sum"), rate=("defaulted", "mean"))
credit_grp["rate"] *= 100

# threshold trade-off
thresholds = [0.10, 0.15, 0.20, 0.25, 0.30, 0.40]
thr_rows = []
for th in thresholds:
    f = df.risk_score >= th
    t = int((f & (df.defaulted == 1)).sum())
    thr_rows.append(dict(th=th, flagged=int(f.sum()),
                         precision=t / f.sum() * 100,
                         recall=t / defaults * 100))
thr = pd.DataFrame(thr_rows)

# employment flag rates at 0.20
emp = pd.DataFrame({
    name: {"n": len(g),
           "default_rate": g.defaulted.mean() * 100,
           "flag_rate": (g.risk_score >= TH).mean() * 100}
    for name, g in df.groupby("employment")}).T

print(f"loans={N} defaults={defaults} ({default_rate:.2f}%) "
      f"fraud={fraud_n} ({fraud_rate:.2f}%)")
print(f"@0.20 flagged={flagged} TP={tp} FP={fp} FN={fn} TN={tn} "
      f"precision={precision:.1f}% recall={recall:.1f}% acc={accuracy_th:.1f}%")
print("matrix default %:\n", matrix_rate.round(1).to_string())
print("score bands:\n", score_grp.round(2).to_string())
print("thresholds:\n", thr.round(1).to_string())
print("employment:\n", emp.round(2).to_string())

# ------------------------------------------------------------------- design
CHARCOAL = "#262626"
RED = "#B42318"
DARK_RED = "#7A1F1F"
AMBER = "#D97706"
PALE = "#FFF4E0"
GREY = "#5B5B5B"
LINE = "#D9D9D9"
risk_cmap = LinearSegmentedColormap.from_list(
    "risk", ["#FFF7E6", "#FDE68A", "#F59E0B", "#EA580C", "#B42318", "#6B1111"])

plt.rcParams["font.family"] = "Liberation Sans"  # Arial-metric equivalent
fig = plt.figure(figsize=(16, 10.4), dpi=200)
fig.patch.set_facecolor("white")

# header band
fig.patches.append(Rectangle((0, 0.905), 1, 0.095, transform=fig.transFigure,
                             facecolor=CHARCOAL, zorder=0))
fig.patches.append(Rectangle((0, 0.905), 0.012, 0.095, transform=fig.transFigure,
                             facecolor=RED, zorder=1))
fig.text(0.028, 0.968, "Credit Risk & Fraud Audit", color="white",
         fontsize=25, fontweight="bold", va="center")
fig.text(0.028, 0.932, "Where defaults concentrate, and what a review threshold really catches",
         color="#D6D6D6", fontsize=12.5, va="center")
fig.text(0.972, 0.952, "SYNTHETIC DATA", color="#FFB4A8", fontsize=14,
         fontweight="bold", ha="right", va="center",
         bbox=dict(boxstyle="round,pad=0.45", facecolor="none",
                   edgecolor="#FF8A7A", linewidth=1.6))
fig.text(0.972, 0.923, "30,000 invented loans · not for lending decisions",
         color="#D6D6D6", fontsize=10.5, ha="right", va="center")

# KPI row
kpis = [
    ("LOANS REVIEWED", f"{N:,}", "synthetic portfolio", CHARCOAL),
    ("DEFAULTS", f"{defaults:,}", f"{default_rate:.2f}% of all loans", RED),
    ("FRAUD FLAGS", f"{fraud_n}", f"{fraud_rate:.2f}% of loans · only "
     f"{int(df.loc[df.fraud_flag==1,'defaulted'].sum())} defaulted", AMBER),
    ("FLAGGED AT 0.20", f"{flagged:,}", f"{flagged_share:.1f}% sent to review", RED),
    ("CAUGHT / MISSED", f"{tp:,} / {fn:,}",
     f"{precision:.1f}% precision · {recall:.1f}% recall", CHARCOAL),
]
for i, (label, value, sub, colour) in enumerate(kpis):
    x = 0.028 + i * 0.1915
    fig.patches.append(FancyBboxPatch(
        (x, 0.812), 0.178, 0.074, transform=fig.transFigure,
        boxstyle="round,pad=0,rounding_size=0.006",
        facecolor="white", edgecolor=LINE, linewidth=1.1, zorder=1))
    fig.patches.append(Rectangle((x, 0.878), 0.178, 0.008,
                                 transform=fig.transFigure,
                                 facecolor=colour, zorder=2))
    fig.text(x + 0.012, 0.866, label, fontsize=9.5, color=GREY,
             fontweight="bold", va="center")
    fig.text(x + 0.012, 0.843, value, fontsize=21, color=CHARCOAL,
             fontweight="bold", va="center")
    fig.text(x + 0.012, 0.822, sub, fontsize=9.3, color=GREY, va="center")

# ---- centrepiece: risk matrix
ax = fig.add_axes([0.075, 0.305, 0.435, 0.425])
vals = matrix_rate.values
im = ax.imshow(vals, cmap=risk_cmap, vmin=0, vmax=55, aspect="auto")
ax.set_xticks(range(5), emi_labels, fontsize=11)
ax.set_yticks(range(5), credit_labels, fontsize=11)
ax.set_xlabel("EMI burden (EMI as share of monthly income)", fontsize=11.5,
              fontweight="bold", labelpad=8)
ax.set_ylabel("Credit score band", fontsize=11.5, fontweight="bold")
ax.tick_params(length=0)
for spine in ax.spines.values():
    spine.set_color(CHARCOAL); spine.set_linewidth(1.2)
ax.set_xticks(np.arange(-0.5, 5, 1), minor=True)
ax.set_yticks(np.arange(-0.5, 5, 1), minor=True)
ax.grid(which="minor", color="white", linewidth=2.2)
ax.tick_params(which="minor", length=0)
for r in range(5):
    for c in range(5):
        v, n = vals[r, c], int(matrix_n.values[r, c])
        tc = "white" if v >= 24 else CHARCOAL
        ax.text(c, r - 0.13, f"{v:.1f}%", ha="center", va="center",
                fontsize=13.5, fontweight="bold", color=tc)
        ax.text(c, r + 0.22, f"n={n:,}", ha="center", va="center",
                fontsize=8.8, color=tc)
# outline worst and safest cells
ax.add_patch(Rectangle((3.5, -0.5), 1, 1, fill=False, edgecolor=CHARCOAL,
                       linewidth=2.6))
ax.add_patch(Rectangle((-0.5, 3.5), 1, 1, fill=False, edgecolor=CHARCOAL,
                       linewidth=2.6, linestyle=(0, (4, 2))))
fig.text(0.028, 0.772, "Risk matrix — default rate by credit score × EMI burden",
         fontsize=15, fontweight="bold", color=CHARCOAL)
fig.text(0.028, 0.748, "Cell = default % (loans in cell below).  Worst corner: score <600 with EMI burden "
         f">40% — {vals[0,4]:.1f}%.  Safest: 750+ at ≤10% — {vals[4,0]:.1f}%.",
         fontsize=10.3, color=GREY)
cb = fig.colorbar(im, ax=ax, fraction=0.035, pad=0.015,
                  ticks=[0, 10, 20, 30, 40, 50])
cb.ax.set_yticklabels(["0%", "10%", "20%", "30%", "40%", "50%"])
cb.ax.tick_params(labelsize=9, length=0)
cb.outline.set_visible(False)
fig.text(0.028, 0.261, f"Audit note: the >40% column includes {emi_over_100_n:,} loans with EMI burden above 100% "
         f"of income ({emi_over_100_rate:.1f}% default) —\ncheck that field before trusting the column.",
         fontsize=9.8, color=DARK_RED, va="top", linespacing=1.45)

# ---- right top: default rate by risk-score band
ax2 = fig.add_axes([0.605, 0.570, 0.365, 0.160])
bar_colours = [risk_cmap(float(min(v / 55, 1))) for v in score_grp["rate"]]
bars = ax2.bar([f"{lab}\nn={int(n):,}" for lab, n in zip(score_labels, score_grp["n"])], score_grp["rate"], color=bar_colours,
               edgecolor=CHARCOAL, linewidth=0.7, width=0.68)
for bar, (_, row) in zip(bars, score_grp.iterrows()):
    ax2.text(bar.get_x() + bar.get_width() / 2, row["rate"] + 1.4,
             f"{row['rate']:.1f}%", ha="center", fontsize=11,
             fontweight="bold", color=CHARCOAL)
    pass
ax2.set_ylim(0, 68)
ax2.set_ylabel("Default %", fontsize=10.5, fontweight="bold")
ax2.set_xlabel("")
ax2.tick_params(labelsize=9.8, length=0)
ax2.set_yticks([0, 20, 40, 60], ["0%", "20%", "40%", "60%"])
ax2.grid(axis="y", color=LINE, linewidth=0.7)
ax2.set_axisbelow(True)
for s in ["top", "right", "left"]:
    ax2.spines[s].set_visible(False)
ax2.spines["bottom"].set_color(CHARCOAL)
fig.text(0.575, 0.772, "The score ranks risk well", fontsize=15,
         fontweight="bold", color=CHARCOAL)
fig.text(0.575, 0.748, "Default rate rises in every band — but a 0.30 score is not a 30% "
         "chance of default.", fontsize=10.3, color=GREY)

# ---- right bottom: threshold trade-off
ax3 = fig.add_axes([0.605, 0.295, 0.365, 0.175])
ax3b = ax3.twinx()
ax3.set_zorder(ax3b.get_zorder() + 1)
ax3.patch.set_visible(False)
ax3b.bar(thr.th, thr.flagged, width=0.028, color="#F5D6A0",
         edgecolor=AMBER, linewidth=0.8, zorder=1)
for _, row in thr.iterrows():
    ax3b.text(row.th, row.flagged - 1250, f"{int(row.flagged):,}",
              ha="center", fontsize=8.8, color="#8A5A00")
ax3.plot(thr.th, thr.precision, color=RED, marker="o", linewidth=2.6,
         markersize=6, zorder=3, label="Precision — flagged loans that defaulted")
ax3.plot(thr.th, thr.recall, color=CHARCOAL, marker="s", linewidth=2.4,
         linestyle="--", markersize=5.5, zorder=3,
         label="Recall — defaults caught")
ax3.scatter([TH], [precision], s=190, facecolor="none", edgecolor=RED,
            linewidth=2.2, zorder=4)
ax3.annotate(f"0.20: {precision:.1f}% precision\n{recall:.1f}% recall",
             (TH, precision), xytext=(0.300, 63), fontsize=10, zorder=10,
             bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='none', alpha=0.9),
             fontweight="bold", color=RED,
             arrowprops=dict(arrowstyle="-", color=RED, linewidth=1.2))
ax3.set_xlim(0.085, 0.415); ax3.set_ylim(0, 88)
ax3b.set_ylim(0, 17500)
ax3.set_xticks(thresholds, [f"{t:.2f}" for t in thresholds], fontsize=10)
ax3.set_yticks([0, 25, 50, 75], ["0%", "25%", "50%", "75%"])
ax3.tick_params(labelsize=10, length=0)
ax3b.tick_params(labelleft=False, labelright=False, length=0)
ax3.set_xlabel("Review threshold (flag if risk score ≥ threshold)",
               fontsize=10.5, fontweight="bold")
ax3.set_ylabel("Precision / recall", fontsize=10.5, fontweight="bold")
ax3.grid(axis="y", color=LINE, linewidth=0.7); ax3.set_axisbelow(True)
for s in ["top", "right", "left"]:
    ax3.spines[s].set_visible(False)
ax3.spines["bottom"].set_color(CHARCOAL)
for s in ax3b.spines.values():
    s.set_visible(False)
ax3.legend(loc="upper left", fontsize=9.2, frameon=False,
           bbox_to_anchor=(-0.02, 1.16))
fig.text(0.575, 0.505, "Threshold trade-off — bars show loans flagged for review",
         fontsize=15, fontweight="bold", color=CHARCOAL)

# ---- audit notes row
notes = [
    ("Accuracy trap", f"“Nobody defaults” scores {do_nothing_acc:.2f}% accuracy and catches nothing. "
     f"The 0.20 rule scores {accuracy_th:.1f}% and catches {tp:,} defaults."),
    ("Fraud flag does not separate", f"Flagged loans defaulted at {fraud_default_rate:.1f}% vs "
     f"{nonfraud_default_rate:.1f}% for the rest — in this synthetic data the flag adds no signal."),
    ("Fairness check needed", f"Self-employed borrowers are flagged at "
     f"{emp.loc['Self-employed','flag_rate']:.1f}% vs {emp.loc['Salaried','flag_rate']:.1f}% for salaried "
     f"(default {emp.loc['Self-employed','default_rate']:.1f}% vs {emp.loc['Salaried','default_rate']:.1f}%). "
     "Synthetic data — note it, don't conclude from it."),
]
for i, (title, body) in enumerate(notes):
    x = 0.028 + i * 0.322
    fig.patches.append(Rectangle((x, 0.183), 0.004, 0.048,
                                 transform=fig.transFigure, facecolor=AMBER,
                                 zorder=1))
    fig.text(x + 0.014, 0.224, title, fontsize=11.5, fontweight="bold",
             color=CHARCOAL, va="center")
    # wrap manually at ~52 chars
    words, lines, cur = body.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > 54:
            lines.append(cur); cur = w
        else:
            cur = f"{cur} {w}".strip()
    lines.append(cur)
    fig.text(x + 0.014, 0.209, "\n".join(lines[:3]), fontsize=9.7,
             color=GREY, va="top", linespacing=1.4)

# ---- decision strip
fig.patches.append(Rectangle((0, 0), 1, 0.155, transform=fig.transFigure,
                             facecolor=CHARCOAL, zorder=0))
fig.patches.append(Rectangle((0, 0.155), 1, 0.007, transform=fig.transFigure,
                             facecolor=RED, zorder=1))
fig.text(0.028, 0.122, "DECISION", fontsize=12, fontweight="bold",
         color="#FFB4A8", va="center")
fig.text(0.028, 0.092,
         f"Keep 0.20 only as a learning review queue: it flags {flagged:,} loans, catches {tp:,} of "
         f"{defaults:,} defaults,\nand raises {fp:,} false alarms — about {fp/tp:.1f} false alarms per default caught. "
         f"{fn:,} defaults still slip through.",
         fontsize=12.5, color="white", va="center", linespacing=1.5)
fig.text(0.972, 0.092,
         "No cost data, no dates,\nno real borrowers —\nso no lending decision\ncan come from this.",
         fontsize=11, color="#D6D6D6", ha="right", va="center", linespacing=1.45)
fig.text(0.028, 0.022, "Source: data/loans.csv (synthetic, invented for learning) · every number recomputed by python/dashboard_risk.py",
         fontsize=9.3, color="#A8A8A8", va="center")

out_png = ROOT / "charts" / "dashboard.png"
out_png.parent.mkdir(exist_ok=True)
fig.savefig(out_png, facecolor="white")
plt.close(fig)
print("wrote", out_png)

# --------------------------------------------------------------------- HTML
def cell_colour(v):
    r, g, b, _ = risk_cmap(float(min(v / 55, 1)))
    return f"rgb({int(r*255)},{int(g*255)},{int(b*255)})"

matrix_cells = ""
for r, cl in enumerate(credit_labels):
    matrix_cells += f'<tr><th>{html_lib.escape(cl)}</th>'
    for c in range(5):
        v, n = vals[r, c], int(matrix_n.values[r, c])
        tc = "#fff" if v >= 24 else "#262626"
        matrix_cells += (f'<td style="background:{cell_colour(v)};color:{tc}">'
                         f'<strong>{v:.1f}%</strong><span>n={n:,}</span></td>')
    matrix_cells += "</tr>"

score_bars = ""
for label, row in score_grp.iterrows():
    score_bars += (
        f'<div class="bar-row"><span class="bar-lab">{label}</span>'
        f'<div class="bar-track"><div class="bar" style="width:{row["rate"]/65*100:.1f}%;'
        f'background:{cell_colour(row["rate"])}"></div></div>'
        f'<span class="bar-val">{row["rate"]:.1f}%</span>'
        f'<span class="bar-n">n={int(row["n"]):,}</span></div>')

thr_rows_html = ""
for _, row in thr.iterrows():
    cls = ' class="hl"' if row.th == TH else ""
    thr_rows_html += (f"<tr{cls}><td>{row.th:.2f}</td><td>{int(row.flagged):,}</td>"
                      f"<td>{row.precision:.1f}%</td><td>{row.recall:.1f}%</td></tr>")

html_doc = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Credit Risk &amp; Fraud Audit — synthetic dashboard</title>
<style>
*{{box-sizing:border-box}}
body{{font-family:Arial,Helvetica,sans-serif;margin:0;background:#fff;color:#262626}}
h1,h2,h3{{font-family:Calibri,Arial,sans-serif}}
header{{background:#262626;color:#fff;padding:24px 32px;border-left:14px solid #B42318;
 display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap}}
header h1{{margin:0;font-size:30px}}
header p{{margin:6px 0 0;color:#d6d6d6;font-size:15px}}
.stamp{{border:2px solid #ff8a7a;color:#ffb4a8;border-radius:6px;padding:8px 14px;
 font-family:Calibri,Arial,sans-serif;font-weight:bold;text-align:center}}
.stamp small{{display:block;color:#d6d6d6;font-weight:normal;margin-top:3px}}
.wrap{{max-width:1180px;margin:0 auto;padding:22px 20px 8px}}
.kpis{{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:12px}}
.kpi{{border:1px solid #d9d9d9;border-top:7px solid #262626;border-radius:6px;padding:13px 15px}}
.kpi.red{{border-top-color:#B42318}} .kpi.amber{{border-top-color:#D97706}}
.kpi .l{{font-size:11px;letter-spacing:.12em;color:#5b5b5b;font-weight:bold}}
.kpi .v{{font-family:Calibri,Arial,sans-serif;font-size:30px;font-weight:bold;margin:4px 0}}
.kpi .s{{font-size:12.5px;color:#5b5b5b;line-height:1.45}}
.grid{{display:grid;grid-template-columns:1.15fr 1fr;gap:28px;margin-top:28px}}
@media(max-width:860px){{.grid{{grid-template-columns:1fr}}}}
h2{{font-size:20px;margin:0 0 6px}} .sub{{color:#5b5b5b;font-size:13.5px;line-height:1.55;margin:0 0 14px}}
table.matrix{{border-collapse:separate;border-spacing:3px;width:100%}}
table.matrix th{{font-family:Calibri,Arial,sans-serif;font-size:13.5px;padding:6px}}
table.matrix td{{text-align:center;padding:13px 4px;border-radius:4px;width:17%}}
table.matrix td strong{{display:block;font-size:19px;font-family:Calibri,Arial,sans-serif}}
table.matrix td span{{font-size:11.5px;opacity:.85}}
.warn{{color:#7a1f1f;font-size:13px;line-height:1.55}}
.bar-row{{display:grid;grid-template-columns:88px 1fr 58px 76px;align-items:center;gap:10px;margin:9px 0;font-size:13px}}
.bar-track{{background:#f3f3f3;height:24px;border-radius:3px}}
.bar{{height:24px;border-radius:3px;border:1px solid #262626}}
.bar-val{{font-weight:bold}} .bar-n{{color:#5b5b5b}}
table.thr{{width:100%;border-collapse:collapse;font-size:14px;margin-top:8px}}
table.thr th{{background:#262626;color:#fff;font-family:Calibri,Arial,sans-serif;padding:9px;text-align:right}}
table.thr th:first-child{{text-align:left}}
table.thr td{{padding:8px 9px;border-bottom:1px solid #d9d9d9;text-align:right}}
table.thr td:first-child{{text-align:left}}
table.thr tr.hl td{{background:#fdecea;font-weight:bold}}
.notes{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:20px;margin:30px 0 6px}}
.note{{border-left:5px solid #D97706;padding-left:14px}}
.note h3{{margin:0 0 6px;font-size:16px}}
.note p{{margin:0;color:#5b5b5b;font-size:13.5px;line-height:1.6}}
.decision{{background:#262626;color:#fff;border-top:8px solid #B42318;margin-top:26px;
 padding:22px 32px;display:flex;justify-content:space-between;gap:26px;flex-wrap:wrap}}
.decision .tag{{color:#ffb4a8;font-family:Calibri,Arial,sans-serif;font-weight:bold;letter-spacing:.14em}}
.decision p{{font-size:16px;line-height:1.65;margin:8px 0 0;max-width:760px}}
.decision .side{{color:#d6d6d6;font-size:14px;line-height:1.65}}
footer{{background:#262626;color:#a8a8a8;font-size:12.5px;padding:0 32px 18px}}
</style></head><body>
<header>
 <div><h1>Credit Risk &amp; Fraud Audit</h1>
 <p>Where defaults concentrate, and what a review threshold really catches</p></div>
 <div class="stamp">SYNTHETIC DATA<small>30,000 invented loans · not for lending decisions</small></div>
</header>
<div class="wrap">
 <section class="kpis">
  <div class="kpi"><div class="l">LOANS REVIEWED</div><div class="v">{N:,}</div><div class="s">synthetic portfolio</div></div>
  <div class="kpi red"><div class="l">DEFAULTS</div><div class="v">{defaults:,}</div><div class="s">{default_rate:.2f}% of all loans</div></div>
  <div class="kpi amber"><div class="l">FRAUD FLAGS</div><div class="v">{fraud_n}</div><div class="s">{fraud_rate:.2f}% of loans · only {int(df.loc[df.fraud_flag==1,'defaulted'].sum())} defaulted</div></div>
  <div class="kpi red"><div class="l">FLAGGED AT 0.20</div><div class="v">{flagged:,}</div><div class="s">{flagged_share:.1f}% sent to review</div></div>
  <div class="kpi"><div class="l">CAUGHT / MISSED</div><div class="v">{tp:,} / {fn:,}</div><div class="s">{precision:.1f}% precision · {recall:.1f}% recall</div></div>
 </section>
 <div class="grid">
  <section>
   <h2>Risk matrix — default rate by credit score × EMI burden</h2>
   <p class="sub">Cell = default % (loans in cell below). Worst corner: score &lt;600 with EMI burden
   &gt;40% — {vals[0,4]:.1f}%. Safest: 750+ at ≤10% — {vals[4,0]:.1f}%.</p>
   <table class="matrix"><tr><th></th>{''.join(f'<th>{e}</th>' for e in emi_labels)}</tr>
   {matrix_cells}</table>
   <p class="warn">Audit note: the &gt;40% column includes {emi_over_100_n:,} loans with EMI burden above
   100% of income ({emi_over_100_rate:.1f}% default) — check that field before trusting the column.</p>
  </section>
  <section>
   <h2>The score ranks risk well</h2>
   <p class="sub">Default rate rises in every risk-score band — but a 0.30 score is not a 30% chance of default.</p>
   {score_bars}
   <h2 style="margin-top:26px">Threshold trade-off</h2>
   <p class="sub">Lower the threshold and you catch more defaults, but the review queue explodes.</p>
   <table class="thr"><tr><th>Threshold</th><th>Flagged</th><th>Precision</th><th>Recall</th></tr>
   {thr_rows_html}</table>
  </section>
 </div>
 <section class="notes">
  <div class="note"><h3>Accuracy trap</h3><p>“Nobody defaults” scores {do_nothing_acc:.2f}% accuracy and
  catches nothing. The 0.20 rule scores {accuracy_th:.1f}% and catches {tp:,} defaults.</p></div>
  <div class="note"><h3>Fraud flag does not separate</h3><p>Flagged loans defaulted at
  {fraud_default_rate:.1f}% vs {nonfraud_default_rate:.1f}% for the rest — in this synthetic data the flag adds no signal.</p></div>
  <div class="note"><h3>Fairness check needed</h3><p>Self-employed borrowers are flagged at
  {emp.loc['Self-employed','flag_rate']:.1f}% vs {emp.loc['Salaried','flag_rate']:.1f}% for salaried
  (default {emp.loc['Self-employed','default_rate']:.1f}% vs {emp.loc['Salaried','default_rate']:.1f}%).
  Synthetic data — note it, don't conclude from it.</p></div>
 </section>
</div>
<section class="decision">
 <div><div class="tag">DECISION</div>
 <p>Keep 0.20 only as a learning review queue: it flags {flagged:,} loans, catches {tp:,} of {defaults:,}
 defaults, and raises {fp:,} false alarms — about {fp/tp:.1f} false alarms per default caught.
 {fn:,} defaults still slip through.</p></div>
 <div class="side">No cost data, no dates,<br>no real borrowers —<br>so no lending decision<br>can come from this.</div>
</section>
<footer>Source: data/loans.csv (synthetic, invented for learning) · every number recomputed by python/dashboard_risk.py</footer>
</body></html>
"""
(ROOT / "dashboard.html").write_text(html_doc, encoding="utf-8")
print("wrote", ROOT / "dashboard.html")

# -------------------------------------------------------------------- Excel
from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.chart.marker import DataPoint
from openpyxl.chart.shapes import GraphicalProperties
from openpyxl.drawing.fill import PatternFillProperties, ColorChoice
from openpyxl.drawing.line import LineProperties
from openpyxl.formatting.rule import ColorScaleRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

wb = Workbook()
dash = wb.active; dash.title = "Dashboard"
calc = wb.create_sheet("Calculations")
data_ws = wb.create_sheet("Data")

HEAD = Font(name="Calibri", bold=True, color="262626")
HEAD_W = Font(name="Calibri", bold=True, color="FFFFFF")
BODY = Font(name="Arial", color="262626")
BODY_S = Font(name="Arial", size=9.5, color="5B5B5B")
FILL_CHAR = PatternFill("solid", fgColor="262626")
FILL_RED = PatternFill("solid", fgColor="B42318")
FILL_AMBER = PatternFill("solid", fgColor="D97706")
FILL_PALE = PatternFill("solid", fgColor="FFF4E0")
THIN = Border(*[Side(style="thin", color="D9D9D9")] * 4)
LAST = N + 1  # last data row

# Data sheet: full synthetic loan file
raw = pd.read_csv(ROOT / "data" / "loans.csv")
for c, col in enumerate(raw.columns, 1):
    cell = data_ws.cell(row=1, column=c, value=col)
    cell.font = HEAD_W; cell.fill = FILL_CHAR
    cell.alignment = Alignment(horizontal="center")
    data_ws.column_dimensions[get_column_letter(c)].width = max(12, len(col) + 2)
for row in raw.itertuples(index=False):
    data_ws.append(list(row))
data_ws.freeze_panes = "A2"
data_ws.auto_filter.ref = f"A1:N{LAST}"
data_ws.sheet_properties.tabColor = "262626"

D = "Data!"
def rng(col): return f"{D}${col}$2:${col}${LAST}"

# Calculations -------------------------------------------------------------
calc.sheet_properties.tabColor = "D97706"
for col, w in zip("ABCDEFGH", [26, 16, 16, 16, 16, 16, 16, 18]):
    calc.column_dimensions[col].width = w

def section(ws, row, text):
    c = ws.cell(row=row, column=1, value=text)
    c.font = Font(name="Calibri", bold=True, size=13, color="FFFFFF")
    c.fill = FILL_CHAR
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=8)
    return row + 1

def header_row(ws, row, values):
    for c, v in enumerate(values, 1):
        cell = ws.cell(row=row, column=c, value=v)
        cell.font = HEAD_W; cell.fill = PatternFill("solid", fgColor="595959")
        cell.alignment = Alignment(horizontal="center", wrap_text=True)
        cell.border = THIN
    return row + 1

r = section(calc, 1, "Key figures (live formulas over Data)")
kpi_formulas = [
    ("Loans reviewed", f"=COUNT({rng('A')})", '#,##0'),
    ("Defaults", f"=SUM({rng('L')})", '#,##0'),
    ("Default rate", "=B3/B2", '0.00%'),
    ("Fraud flags", f"=SUM({rng('N')})", '#,##0'),
    ("Fraud-flagged loans that defaulted",
     f"=SUMIFS({rng('L')},{rng('N')},1)", '#,##0'),
    ("Flagged at risk score >= 0.20",
     f'=COUNTIF({rng("M")},">=0.2")', '#,##0'),
    ("Defaults caught (true positives)",
     f'=COUNTIFS({rng("M")},">=0.2",{rng("L")},1)', '#,##0'),
    ("False alarms (false positives)",
     f'=COUNTIFS({rng("M")},">=0.2",{rng("L")},0)', '#,##0'),
    ("Defaults missed (false negatives)",
     f'=COUNTIFS({rng("M")},"<0.2",{rng("L")},1)', '#,##0'),
    ("Precision at 0.20", "=B8/B7", '0.0%'),
    ("Recall at 0.20", "=B8/B3", '0.0%'),
    ("Accuracy at 0.20", "=(B8+COUNTIFS(Data!$M$2:$M$%d,\"<0.2\",Data!$L$2:$L$%d,0))/B2" % (LAST, LAST), '0.0%'),
    ("Accuracy of 'nobody defaults'", "=1-B4", '0.00%'),
    ("Loans with EMI burden > 100% of income",
     f'=COUNTIF({rng("J")},">1")', '#,##0'),
    ("Default rate where EMI burden > 100%",
     f'=IFERROR(SUMIFS({rng("L")},{rng("J")},">1")/B15,"")', '0.0%'),
]
# rows: section at 1, so KPIs start row 2; fix self-references accordingly
# B2 loans, B3 defaults, B4 rate, B5 fraud, B6 fraud-defaulted, B7 flagged,
# B8 TP, B9 FP, B10 FN, B11 precision, B12 recall, B13 acc, B14 do-nothing,
# B15 emi>100 n, B16 emi>100 rate
kpi_formulas[2] = ("Default rate", "=B3/B2", '0.00%')
kpi_formulas[9] = ("Precision at 0.20", "=B8/B7", '0.0%')
kpi_formulas[10] = ("Recall at 0.20", "=B8/B3", '0.0%')
kpi_formulas[12] = ("Accuracy of 'nobody defaults'", "=1-B4", '0.00%')
kpi_formulas[14] = ("Default rate where EMI burden > 100%",
                    f'=IFERROR(SUMIFS({rng("L")},{rng("J")},">1")/B15,"")', '0.0%')
for i, (label, formula, fmt) in enumerate(kpi_formulas):
    row = 2 + i
    a = calc.cell(row=row, column=1, value=label); a.font = BODY
    b = calc.cell(row=row, column=2, value=formula)
    b.font = Font(name="Arial", bold=True); b.number_format = fmt
    b.alignment = Alignment(horizontal="right")

credit_crit = [("<600", [("<600", None)]),
               ("600-649", [(">=600", None), ("<=649", None)]),
               ("650-699", [(">=650", None), ("<=699", None)]),
               ("700-749", [(">=700", None), ("<=749", None)]),
               ("750+", [(">=750", None)])]
emi_crit = [("<=10%", [("<=0.1", None)]),
            ("10-20%", [(">0.1", None), ("<=0.2", None)]),
            ("20-30%", [(">0.2", None), ("<=0.3", None)]),
            ("30-40%", [(">0.3", None), ("<=0.4", None)]),
            (">40%", [(">0.4", None)])]

def crit_args(col, crits):
    return ",".join(f'{rng(col)},"{c}"' for c, _ in crits)

r = section(calc, 18, "Risk matrix - default rate by credit score band x EMI burden")
r = header_row(calc, r, ["Credit score \\ EMI burden"] + [e for e, _ in emi_crit])
MATRIX_TOP = r
for label, cc in credit_crit:
    a = calc.cell(row=r, column=1, value=label); a.font = HEAD; a.border = THIN
    for j, (_, ec) in enumerate(emi_crit):
        args = crit_args("F", cc) + "," + crit_args("J", ec)
        cell = calc.cell(row=r, column=2 + j,
                         value=f"=IFERROR(SUMIFS({rng('L')},{args})/COUNTIFS({args}),\"\")")
        cell.number_format = '0.0%'; cell.font = BODY; cell.border = THIN
        cell.alignment = Alignment(horizontal="center")
    r += 1
MATRIX_BOT = r - 1
calc.conditional_formatting.add(
    f"B{MATRIX_TOP}:F{MATRIX_BOT}",
    ColorScaleRule(start_type="num", start_value=0, start_color="FFF7E6",
                   mid_type="num", mid_value=0.25, mid_color="F59E0B",
                   end_type="num", end_value=0.55, end_color="6B1111"))

r += 1
r = section(calc, r, "Risk matrix - loans per cell")
r = header_row(calc, r, ["Credit score \\ EMI burden"] + [e for e, _ in emi_crit])
COUNT_TOP = r
for label, cc in credit_crit:
    a = calc.cell(row=r, column=1, value=label); a.font = HEAD; a.border = THIN
    for j, (_, ec) in enumerate(emi_crit):
        args = crit_args("F", cc) + "," + crit_args("J", ec)
        cell = calc.cell(row=r, column=2 + j, value=f"=COUNTIFS({args})")
        cell.number_format = '#,##0'; cell.font = BODY; cell.border = THIN
        cell.alignment = Alignment(horizontal="center")
    r += 1

r += 1
r = section(calc, r, "Default rate by risk-score band")
r = header_row(calc, r, ["Risk-score band", "Loans", "Defaults", "Default rate"])
SCORE_TOP = r
score_crit = [("<0.05", [("<0.05", None)]),
              ("0.05-<0.10", [(">=0.05", None), ("<0.10", None)]),
              ("0.10-<0.20", [(">=0.10", None), ("<0.20", None)]),
              ("0.20-<0.30", [(">=0.20", None), ("<0.30", None)]),
              ("0.30-<0.40", [(">=0.30", None), ("<0.40", None)]),
              ("0.40+", [(">=0.40", None)])]
for label, cc in score_crit:
    args = crit_args("M", cc)
    calc.cell(row=r, column=1, value=label).font = BODY
    n_c = calc.cell(row=r, column=2, value=f"=COUNTIFS({args})")
    d_c = calc.cell(row=r, column=3, value=f"=SUMIFS({rng('L')},{args})")
    rate_c = calc.cell(row=r, column=4, value=f"=IFERROR(C{r}/B{r},\"\")")
    for cell, fmt in [(n_c, '#,##0'), (d_c, '#,##0'), (rate_c, '0.0%')]:
        cell.font = BODY; cell.number_format = fmt; cell.border = THIN
    r += 1
SCORE_BOT = r - 1

r += 1
r = section(calc, r, "Threshold trade-off (flag if risk score >= threshold)")
r = header_row(calc, r, ["Threshold", "Flagged", "Defaults caught",
                         "Precision", "Recall"])
THR_TOP = r
for th in thresholds:
    calc.cell(row=r, column=1, value=th).font = BODY
    calc.cell(row=r, column=1).number_format = '0.00'
    f_c = calc.cell(row=r, column=2, value=f'=COUNTIF({rng("M")},">="&A{r})')
    t_c = calc.cell(row=r, column=3,
                    value=f'=COUNTIFS({rng("M")},">="&A{r},{rng("L")},1)')
    p_c = calc.cell(row=r, column=4, value=f"=IFERROR(C{r}/B{r},\"\")")
    rec_c = calc.cell(row=r, column=5, value=f"=IFERROR(C{r}/$B$3,\"\")")
    for cell, fmt in [(f_c, '#,##0'), (t_c, '#,##0'),
                      (p_c, '0.0%'), (rec_c, '0.0%')]:
        cell.font = BODY; cell.number_format = fmt; cell.border = THIN
    if th == TH:
        for c in range(1, 6):
            calc.cell(row=r, column=c).fill = PatternFill("solid", fgColor="FDECEA")
            calc.cell(row=r, column=c).font = Font(name="Arial", bold=True)
    r += 1
THR_BOT = r - 1

r += 1
r = section(calc, r, "Employment check at threshold 0.20")
r = header_row(calc, r, ["Employment", "Loans", "Default rate", "Flag rate"])
for name in ["Business", "Salaried", "Self-employed"]:
    calc.cell(row=r, column=1, value=name).font = BODY
    n_c = calc.cell(row=r, column=2, value=f'=COUNTIF({rng("H")},A{r})')
    d_c = calc.cell(row=r, column=3,
                    value=f'=IFERROR(SUMIF({rng("H")},A{r},{rng("L")})/B{r},"")')
    f_c = calc.cell(row=r, column=4,
                    value=f'=IFERROR(COUNTIFS({rng("H")},A{r},{rng("M")},">=0.2")/B{r},"")')
    for cell, fmt in [(n_c, '#,##0'), (d_c, '0.0%'), (f_c, '0.0%')]:
        cell.font = BODY; cell.number_format = fmt; cell.border = THIN
    r += 1
calc.freeze_panes = "A2"
calc.sheet_properties.pageSetUpPr.fitToPage = True

# Dashboard ----------------------------------------------------------------
dash.sheet_properties.tabColor = "B42318"
dash.sheet_properties.pageSetUpPr.fitToPage = True
dash.page_setup.orientation = "landscape"
dash.page_setup.paperSize = dash.PAPERSIZE_A3
dash.page_setup.fitToWidth = 1; dash.page_setup.fitToHeight = 1
dash.print_options.horizontalCentered = True
for col in range(1, 15):
    dash.column_dimensions[get_column_letter(col)].width = 11.5
dash.column_dimensions["A"].width = 3

for row in range(1, 4):
    for col in range(1, 15):
        dash.cell(row=row, column=col).fill = FILL_CHAR
    dash.row_dimensions[row].height = 26
t = dash["B1"]; t.value = "Credit Risk & Fraud Audit"
t.font = Font(name="Calibri", bold=True, size=22, color="FFFFFF")
t.alignment = Alignment(vertical="center")
dash.row_dimensions[1].height = 34
dash.merge_cells("B1:K1")
s = dash["B3"]
s.value = "Where defaults concentrate, and what a review threshold really catches"
s.font = Font(name="Arial", size=12, color="D6D6D6")
dash.merge_cells("B3:K3")
stamp = dash["L1"]; stamp.value = "SYNTHETIC DATA"
stamp.font = Font(name="Calibri", bold=True, size=14, color="FFB4A8")
stamp.alignment = Alignment(horizontal="right")
dash.merge_cells("L1:M1")
stamp2 = dash["L2"]; stamp2.value = "30,000 invented loans"
stamp2.font = Font(name="Arial", size=10, color="D6D6D6")
stamp2.alignment = Alignment(horizontal="right")
dash.merge_cells("L2:M2")
stamp3 = dash["L3"]; stamp3.value = "not for lending decisions"
stamp3.font = Font(name="Arial", size=10, color="D6D6D6")
stamp3.alignment = Alignment(horizontal="right")
dash.merge_cells("L3:M3")
for row in range(1, 4):
    dash.cell(row=row, column=1).fill = FILL_RED

# KPI boxes: pairs of columns B-C, D-E, F-G, H-I, J-K (L-M spare note)
kpi_boxes = [
    ("LOANS REVIEWED", "=Calculations!B2", '#,##0', "synthetic portfolio", FILL_CHAR),
    ("DEFAULTS", "=Calculations!B3", '#,##0', None, FILL_RED),
    ("FRAUD FLAGS", "=Calculations!B5", '#,##0', None, FILL_AMBER),
    ("FLAGGED AT 0.20", "=Calculations!B7", '#,##0', None, FILL_RED),
    ("CAUGHT / MISSED", None, None, None, FILL_CHAR),
]
for i, (label, formula, fmt, sub, fill) in enumerate(kpi_boxes):
    c0 = 2 + i * 2
    for col in (c0, c0 + 1):
        dash.cell(row=5, column=col).fill = fill
    dash.row_dimensions[5].height = 7
    lab = dash.cell(row=6, column=c0, value=label)
    lab.font = Font(name="Arial", bold=True, size=9, color="5B5B5B")
    dash.merge_cells(start_row=6, start_column=c0, end_row=6, end_column=c0 + 1)
    val = dash.cell(row=7, column=c0)
    if formula:
        val.value = formula; val.number_format = fmt
    else:
        val.value = '=TEXT(Calculations!B8,"#,##0")&" / "&TEXT(Calculations!B10,"#,##0")'
    val.font = Font(name="Calibri", bold=True, size=18, color="262626")
    val.alignment = Alignment(horizontal="left", vertical="center")
    dash.merge_cells(start_row=7, start_column=c0, end_row=7, end_column=c0 + 1)
    sub_c = dash.cell(row=8, column=c0)
    sub_c.font = BODY_S
    dash.merge_cells(start_row=8, start_column=c0, end_row=8, end_column=c0 + 1)
    for row in (6, 7, 8):
        for col in (c0, c0 + 1):
            dash.cell(row=row, column=col).border = THIN
dash["D8"] = '=TEXT(Calculations!B4,"0.00%")&" of all loans"'
dash["F8"] = '=TEXT(Calculations!B5/Calculations!B2,"0.00%")&" of loans, only "&Calculations!B6&" defaulted"'
dash["H8"] = '=TEXT(Calculations!B7/Calculations!B2,"0.0%")&" sent to review"'
dash["J8"] = '=TEXT(Calculations!B11,"0.0%")&" precision, "&TEXT(Calculations!B12,"0.0%")&" recall"'
for addr in ("D8", "F8", "H8", "J8"):
    dash[addr].font = BODY_S

# Matrix on dashboard (values linked to Calculations, conditional formatting)
mt = dash["B10"]
mt.value = "Risk matrix - default rate by credit score x EMI burden"
mt.font = Font(name="Calibri", bold=True, size=15, color="262626")
dash.merge_cells("B10:G10")
ms = dash["B11"]
ms.value = "Cell = default %. Worst corner: <600 with EMI burden >40%. Safest: 750+ at <=10%."
ms.font = BODY_S; dash.merge_cells("B11:G11")
hdr = ["Credit \\ EMI"] + [e for e, _ in emi_crit]
for j, h in enumerate(hdr):
    cell = dash.cell(row=12, column=2 + j, value=h)
    cell.font = HEAD_W; cell.fill = FILL_CHAR
    cell.alignment = Alignment(horizontal="center"); cell.border = THIN
dash.row_dimensions[12].height = 20
for i, (label, _) in enumerate(credit_crit):
    row = 13 + i
    dash.row_dimensions[row].height = 30
    a = dash.cell(row=row, column=2, value=label)
    a.font = HEAD; a.alignment = Alignment(horizontal="center", vertical="center")
    a.border = THIN; a.fill = FILL_PALE
    for j in range(5):
        cell = dash.cell(row=row, column=3 + j,
                         value=f"=Calculations!{get_column_letter(2+j)}{MATRIX_TOP+i}")
        cell.number_format = '0.0%'
        cell.font = Font(name="Calibri", bold=True, size=14)
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = THIN
dash.conditional_formatting.add(
    "C13:G17",
    ColorScaleRule(start_type="num", start_value=0, start_color="FFF7E6",
                   mid_type="num", mid_value=0.25, mid_color="F59E0B",
                   end_type="num", end_value=0.55, end_color="6B1111"))
note = dash["B18"]
note.value = ('="Audit note: the >40% column includes "&TEXT(Calculations!B15,"#,##0")'
              '&" loans with EMI burden above 100% of income ("'
              '&TEXT(Calculations!B16,"0.0%")&" default) - check that field first."')
note.font = Font(name="Arial", size=10, color="7A1F1F")
note.alignment = Alignment(wrap_text=True, vertical="top")
dash.merge_cells("B18:G19")
dash.row_dimensions[18].height = 28

# loan-count mini table under matrix
ct = dash["B21"]; ct.value = "Loans per matrix cell"
ct.font = Font(name="Calibri", bold=True, size=12)
for j, h in enumerate(hdr):
    cell = dash.cell(row=22, column=2 + j, value=h)
    cell.font = Font(name="Calibri", bold=True, size=10, color="FFFFFF")
    cell.fill = PatternFill("solid", fgColor="595959")
    cell.alignment = Alignment(horizontal="center"); cell.border = THIN
for i, (label, _) in enumerate(credit_crit):
    row = 23 + i
    a = dash.cell(row=row, column=2, value=label)
    a.font = Font(name="Calibri", bold=True, size=10); a.border = THIN
    a.alignment = Alignment(horizontal="center")
    for j in range(5):
        cell = dash.cell(row=row, column=3 + j,
                         value=f"=Calculations!{get_column_letter(2+j)}{COUNT_TOP+i}")
        cell.number_format = '#,##0'; cell.font = Font(name="Arial", size=10)
        cell.alignment = Alignment(horizontal="center"); cell.border = THIN

# audit notes under count table
notes_xl = [
    ("Accuracy trap",
     '="\'Nobody defaults\' scores "&TEXT(Calculations!B14,"0.00%")&" accuracy and catches nothing. "'
     '&"The 0.20 rule scores "&TEXT(Calculations!B13,"0.0%")&" and catches "'
     '&TEXT(Calculations!B8,"#,##0")&" defaults."'),
    ("Fraud flag does not separate",
     "Flagged loans defaulted at about the same rate as the rest (see Calculations) - "
     "in this synthetic data the flag adds no signal."),
    ("Fairness check needed",
     "Self-employed borrowers are flagged more often than salaried borrowers "
     "(employment table in Calculations). Synthetic data - note it, do not conclude from it."),
]
row = 29
for title, body in notes_xl:
    dash.cell(row=row, column=2).fill = FILL_AMBER
    t_c = dash.cell(row=row, column=3, value=title)
    t_c.font = Font(name="Calibri", bold=True, size=12)
    dash.merge_cells(start_row=row, start_column=3, end_row=row, end_column=7)
    b_c = dash.cell(row=row + 1, column=3, value=body)
    b_c.font = Font(name="Arial", size=10, color="5B5B5B")
    b_c.alignment = Alignment(wrap_text=True, vertical="top")
    dash.merge_cells(start_row=row + 1, start_column=3, end_row=row + 2, end_column=7)
    dash.row_dimensions[row + 1].height = 30
    row += 4

# Native charts (right side)
bar = BarChart()
bar.type = "col"; bar.style = 2
bar.title = "Default rate by risk-score band"
bar.y_axis.title = "Default rate"
bar.x_axis.title = "Risk-score band"
bar.y_axis.numFmt = '0%'
bar.y_axis.scaling.min = 0; bar.y_axis.scaling.max = 0.65
bar.legend = None
bar_data = Reference(calc, min_col=4, min_row=SCORE_TOP - 1, max_row=SCORE_BOT)
bar_cats = Reference(calc, min_col=1, min_row=SCORE_TOP, max_row=SCORE_BOT)
bar.add_data(bar_data, titles_from_data=True)
bar.set_categories(bar_cats)
bar.shape = 4
bar.width = 15.5; bar.height = 8.2
bar.dataLabels = None
from openpyxl.chart.label import DataLabelList
bar.dataLabels = DataLabelList(); bar.dataLabels.showVal = True
bar.dataLabels.showCatName = False; bar.dataLabels.showSerName = False
bar.dataLabels.showLegendKey = False; bar.dataLabels.showLeaderLines = False
bar.dataLabels.numFmt = '0.0%'
pts = []
for i, (_, srow) in enumerate(score_grp.iterrows()):
    r_, g_, b_, _ = risk_cmap(float(min(srow["rate"] / 55, 1)))
    hexcol = f"{int(r_*255):02X}{int(g_*255):02X}{int(b_*255):02X}"
    pt = DataPoint(idx=i)
    pt.graphicalProperties = GraphicalProperties(
        solidFill=hexcol, ln=LineProperties(solidFill="262626", w=9000))
    pts.append(pt)
bar.series[0].data_points = pts
bar.series[0].graphicalProperties.line.solidFill = "262626"
dash.add_chart(bar, "I10")

line = LineChart()
line.style = 2
line.title = "Threshold trade-off: precision vs recall"
line.y_axis.title = "Precision / recall"
line.x_axis.title = "Review threshold"
line.y_axis.numFmt = '0%'
line.y_axis.scaling.min = 0; line.y_axis.scaling.max = 0.85
line.width = 15.5; line.height = 8.2
line_data = Reference(calc, min_col=4, max_col=5,
                      min_row=THR_TOP - 1, max_row=THR_BOT)
line_cats = Reference(calc, min_col=1, min_row=THR_TOP, max_row=THR_BOT)
line.add_data(line_data, titles_from_data=True)
line.set_categories(line_cats)
line.series[0].graphicalProperties.line.solidFill = "B42318"
line.series[0].graphicalProperties.line.width = 32000
line.series[0].marker.symbol = "circle"
line.series[0].marker.graphicalProperties.solidFill = "B42318"
line.series[0].smooth = False
line.series[1].graphicalProperties.line.solidFill = "262626"
line.series[1].graphicalProperties.line.width = 30000
line.series[1].graphicalProperties.line.dashStyle = "dash"
line.series[1].marker.symbol = "square"
line.series[1].marker.graphicalProperties.solidFill = "262626"
line.series[1].smooth = False
dash.add_chart(line, "I26")

flag_bar = BarChart()
flag_bar.type = "col"; flag_bar.style = 2
flag_bar.title = "Loans flagged for review by threshold"
flag_bar.y_axis.title = "Loans flagged"
flag_bar.x_axis.title = "Review threshold"
flag_bar.legend = None
flag_bar.width = 15.5; flag_bar.height = 7.0
fb_data = Reference(calc, min_col=2, min_row=THR_TOP - 1, max_row=THR_BOT)
flag_bar.add_data(fb_data, titles_from_data=True)
flag_bar.set_categories(line_cats)
flag_bar.series[0].graphicalProperties.solidFill = "F5D6A0"
flag_bar.series[0].graphicalProperties.line.solidFill = "D97706"
flag_bar.dataLabels = DataLabelList(); flag_bar.dataLabels.showVal = True
flag_bar.dataLabels.showCatName = False; flag_bar.dataLabels.showSerName = False
flag_bar.dataLabels.showLegendKey = False; flag_bar.dataLabels.showLeaderLines = False
flag_bar.dataLabels.numFmt = '#,##0'
dash.add_chart(flag_bar, "I42")

# decision strip
drow = 58
for row in range(drow, drow + 4):
    for col in range(1, 15):
        dash.cell(row=row, column=col).fill = FILL_CHAR
    dash.row_dimensions[row].height = 20
for col in range(1, 15):
    dash.cell(row=drow, column=col).fill = FILL_RED
dash.row_dimensions[drow].height = 7
dt = dash.cell(row=drow + 1, column=2, value="DECISION")
dt.font = Font(name="Calibri", bold=True, size=12, color="FFB4A8")
db = dash.cell(row=drow + 2, column=2)
db.value = ('="Keep 0.20 only as a learning review queue: it flags "'
            '&TEXT(Calculations!B7,"#,##0")&" loans, catches "'
            '&TEXT(Calculations!B8,"#,##0")&" of "&TEXT(Calculations!B3,"#,##0")'
            '&" defaults, and raises "&TEXT(Calculations!B9,"#,##0")'
            '&" false alarms. "&TEXT(Calculations!B10,"#,##0")'
            '&" defaults still slip through. No cost data, no dates, no real "'
            '&"borrowers - so no lending decision can come from this."')
db.font = Font(name="Arial", size=12, color="FFFFFF")
db.alignment = Alignment(wrap_text=True, vertical="top")
dash.merge_cells(start_row=drow + 2, start_column=2, end_row=drow + 3, end_column=13)
src = dash.cell(row=drow + 5, column=2,
                value="Source: Data sheet = data/loans.csv (synthetic, invented for learning). "
                      "Every figure is a live formula - see Calculations.")
src.font = BODY_S
dash.merge_cells(start_row=drow + 5, start_column=2, end_row=drow + 5, end_column=13)
dash.sheet_properties.pageSetUpPr.fitToPage = True
dash.print_area = f"A1:N{drow+5}"

out_xlsx = ROOT / "excel" / "Credit_Risk_Dashboard.xlsx"
out_xlsx.parent.mkdir(exist_ok=True)
wb.save(out_xlsx)
print("wrote", out_xlsx)
