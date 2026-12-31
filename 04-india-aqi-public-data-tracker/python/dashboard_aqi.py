"""India AQI tracker dashboard — recomputes everything from data/aqi_daily.csv.

Honesty note: the CSV is a SYNTHETIC demo feed (see its `source` column).
It is not live CPCB data and must not be quoted as a real city's air quality.
The schema is API-ready so a real CPCB / data.gov.in feed can replace it.

Outputs:
  charts/dashboard.png          (matplotlib, Times New Roman + Arial)
  dashboard.html                (same design, inline SVG trend)
  excel/India_AQI_Dashboard.xlsx (native Excel charts + live formulas)

Run from the project root:  python python/dashboard_aqi.py
"""
from pathlib import Path
import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import FancyBboxPatch
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "aqi_daily.csv"

# ---------------------------------------------------------------- palette ---
BG = "#E9EFF3"          # pale sky / grey
PANEL = "#FFFFFF"
INK = "#243746"         # dark slate text
MUTED = "#5B6B78"
BORDER = "#C7D2DB"
MAROON = "#8E2A22"
SLATE_BLUE = "#4A6B8A"
GREEN = "#2E7D52"

# Indian AQI bands: (low, high, label, colour) — green through to maroon
BANDS = [
    (0, 50, "Good", "#009865"),
    (51, 100, "Satisfactory", "#A3C853"),
    (101, 200, "Moderate", "#E8C832"),
    (201, 300, "Poor", "#F29C33"),
    (301, 400, "Very Poor", "#E93F33"),
    (401, 500, "Severe", "#AF2D24"),
]
AQI_CMAP = LinearSegmentedColormap.from_list(
    "aqi", [(0.0, "#009865"), (0.2, "#A3C853"), (0.4, "#E8C832"),
            (0.6, "#F29C33"), (0.8, "#E93F33"), (1.0, "#AF2D24")])

# Times New Roman / Arial where installed; Liberation Serif/Sans are their
# metric-compatible equivalents on Linux. HTML and Excel name Times/Arial.
from matplotlib import font_manager as _fm
_available = {f.name for f in _fm.fontManager.ttflist}
SERIF = "Times New Roman" if "Times New Roman" in _available else "Liberation Serif"
SANS = "Arial" if "Arial" in _available else "Liberation Sans"
plt.rcParams["font.family"] = SANS


_ANCHORS = [(25, "#009865"), (75, "#A3C853"), (150, "#E8C832"),
            (250, "#F29C33"), (350, "#E93F33"), (450, "#AF2D24")]

def aqi_colour(value: float) -> str:
    """Colour on the green-to-maroon AQI scale, anchored at band midpoints
    so a Poor-band average (201-300) reads orange, not yellow."""
    def rgb(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
    if value <= _ANCHORS[0][0]:
        return _ANCHORS[0][1]
    for (x0, c0), (x1, c1) in zip(_ANCHORS, _ANCHORS[1:]):
        if value <= x1:
            f = (value - x0) / (x1 - x0)
            r, g, b = (round(a + f * (bb - a)) for a, bb in zip(rgb(c0), rgb(c1)))
            return f"#{r:02X}{g:02X}{b:02X}"
    return _ANCHORS[-1][1]


# ------------------------------------------------------------------- data ---
def load():
    df = pd.read_csv(DATA, parse_dates=["date"])
    df["month"] = df["date"].dt.month
    city = (df.groupby("city")
              .agg(avg=("aqi", "mean"), median=("aqi", "median"),
                   worst=("aqi", "max"),
                   poor_days=("aqi", lambda s: int((s > 200).sum())),
                   clean_days=("aqi", lambda s: int((s <= 100).sum())),
                   pm25=("pm25", "mean"), days=("aqi", "size"))
              .sort_values("avg", ascending=False))
    monthly_all = df.groupby("month")["aqi"].mean()
    monthly = {c: df[df.city == c].groupby("month")["aqi"].mean()
               for c in ("Delhi", "Chennai")}
    stats = {
        "records": len(df), "cities": df.city.nunique(),
        "poor_total": int((df.aqi > 200).sum()),
        "poor_pct": float((df.aqi > 200).mean() * 100),
        "suspect": int((df.quality_flag == "suspect").sum()),
        "suspect_pct": float((df.quality_flag == "suspect").mean() * 100),
        "jan": float(monthly_all[1]), "jul": float(monthly_all[7]),
        "winter": float(df[df.month.isin([12, 1, 2])].aqi.mean()),
        "monsoon": float(df[df.month.isin([7, 8])].aqi.mean()),
    }
    return df, city, monthly_all, monthly, stats


# -------------------------------------------------------------------- PNG ---
def panel(fig, rect):
    ax = fig.add_axes(rect)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    ax.add_patch(FancyBboxPatch((0, 0), 1, 1, boxstyle="round,pad=0,rounding_size=0.012",
                                facecolor=PANEL, edgecolor=BORDER, linewidth=1.1,
                                transform=ax.transAxes, clip_on=False))
    return ax


def make_png(city, monthly_all, monthly, s):
    fig = plt.figure(figsize=(16, 10), dpi=200)
    fig.patch.set_facecolor(BG)

    # header
    fig.text(0.035, 0.955, "India AQI Tracker", fontsize=31, fontweight="bold",
             fontfamily=SERIF, color=INK, va="top")
    fig.text(0.035, 0.905, "Ten cities, one demo year — ranked by average AQI, "
             "with the bad days counted separately.",
             fontsize=12.5, color=MUTED, va="top")
    badge = fig.add_axes([0.735, 0.895, 0.23, 0.062]); badge.axis("off")
    badge.add_patch(FancyBboxPatch((0, 0), 1, 1, boxstyle="round,pad=0,rounding_size=0.015",
                                   facecolor="#FFF4D6", edgecolor="#D9A441", linewidth=1.2,
                                   transform=badge.transAxes))
    badge.text(0.5, 0.62, "SYNTHETIC DEMO DATA", ha="center", va="center",
               fontsize=11.5, fontweight="bold", color="#7A5410")
    badge.text(0.5, 0.28, "Not live CPCB data — do not quote as real air quality",
               ha="center", va="center", fontsize=8.2, color="#7A5410")

    # KPI cards
    delhi = city.loc["Delhi"]; kolkata = city.loc["Kolkata"]
    kpis = [
        (f"{s['records']:,}", "city-days", f"{s['cities']} cities × 365 days (2025)"),
        (f"{delhi.avg:.0f}", "Delhi average AQI", f"Poor band · {int(delhi.poor_days)} Poor-or-worse days"),
        (f"{s['poor_total']:,}", "Poor-or-worse days", f"{s['poor_pct']:.1f}% of all city-days (AQI > 200)"),
        (f"{s['jan']:.0f} → {s['jul']:.0f}", "January → July", "average AQI, all 10 cities"),
    ]
    for i, (big, label, sub) in enumerate(kpis):
        ax = panel(fig, [0.035 + i * 0.238, 0.775, 0.222, 0.095])
        ax.text(0.06, 0.72, big, fontsize=21, fontweight="bold", fontfamily=SERIF, color=INK, va="center")
        ax.text(0.06, 0.38, label, fontsize=10.5, fontweight="bold", color=INK, va="center")
        ax.text(0.06, 0.14, sub, fontsize=8.6, color=MUTED, va="center")

    # ---- centrepiece: ranked bars on the AQI colour scale
    ax = panel(fig, [0.035, 0.185, 0.565, 0.565])
    ax.text(0.035, 0.945, "Cities ranked by average AQI", fontsize=17,
            fontweight="bold", fontfamily=SERIF, color=INK, va="center")
    ax.text(0.035, 0.895, "Bar colour follows the Indian AQI scale, green to maroon. "
            "Right-hand number = days above 200.", fontsize=9.3, color=MUTED, va="center")
    bars = fig.add_axes([0.115, 0.275, 0.36, 0.40]); bars.set_facecolor(PANEL)
    plot = city.iloc[::-1]  # worst on top
    bars.barh(plot.index, plot.avg, height=0.66,
              color=[aqi_colour(v) for v in plot.avg], edgecolor="none")
    for x in (100, 200, 300):
        bars.axvline(x, color=BORDER, linewidth=0.9, linestyle=(0, (3, 3)), zorder=0)
    for i, (name, row) in enumerate(plot.iterrows()):
        bars.text(row.avg + 5, i, f"{row.avg:.0f}", va="center", fontsize=10,
                  fontweight="bold", color=INK)
        bars.text(365, i, f"{int(row.poor_days)} Poor+ days", va="center",
                  fontsize=9, color=MUTED)
    bars.set_xlim(0, 500); bars.set_xticks([0, 100, 200, 300])
    bars.set_xticklabels(["0", "100\nSatisfactory", "200\nModerate", "300\nPoor"], fontsize=8.2, color=MUTED)
    bars.tick_params(axis="y", labelsize=10.5, length=0, colors=INK)
    for spine in bars.spines.values():
        spine.set_visible(False)
    bars.tick_params(axis="x", length=0)
    # AQI scale strip under the bars
    strip = fig.add_axes([0.115, 0.205, 0.36, 0.028]); strip.axis("off")
    strip.set_xlim(0, 500); strip.set_ylim(0, 1)
    for lo, hi, label, colour in BANDS:
        strip.add_patch(plt.Rectangle((lo, 0.45), hi - lo, 0.55, facecolor=colour, edgecolor="white"))
        strip.text((lo + hi) / 2, 0.18, label, ha="center", va="center", fontsize=6.4, color=MUTED)

    # ---- winter trend beside it
    ax = panel(fig, [0.62, 0.185, 0.345, 0.565])
    ax.text(0.045, 0.945, "Winter is the problem", fontsize=17,
            fontweight="bold", fontfamily=SERIF, color=INK, va="center")
    ax.text(0.045, 0.895, "Monthly average AQI. Shaded months are winter (Dec–Feb).",
            fontsize=9.3, color=MUTED, va="center")
    trend = fig.add_axes([0.665, 0.445, 0.265, 0.225]); trend.set_facecolor(PANEL)
    months = list(range(1, 13))
    trend.axvspan(0.7, 2.5, color="#DCE8F0", zorder=0)
    trend.axvspan(11.5, 12.3, color="#DCE8F0", zorder=0)
    trend.plot(months, monthly["Delhi"].values, color=MAROON, linewidth=2.4, marker="o", ms=3.5, label="Delhi")
    trend.plot(months, monthly_all.values, color=SLATE_BLUE, linewidth=2.2, marker="o", ms=3.5, label="All 10 cities")
    trend.plot(months, monthly["Chennai"].values, color=GREEN, linewidth=2.0, marker="o", ms=3.5, label="Chennai")
    trend.annotate(f"Delhi Feb {monthly['Delhi'][2]:.0f}", (2, monthly["Delhi"][2]),
                   textcoords="offset points", xytext=(4, 6), fontsize=8.6, color=MAROON, fontweight="bold")
    trend.annotate(f"Jul {s['jul']:.0f}", (7, s["jul"]), textcoords="offset points",
                   xytext=(-6, -14), fontsize=8.6, color=SLATE_BLUE, fontweight="bold")
    trend.set_xticks(months)
    trend.set_xticklabels(list("JFMAMJJASOND"), fontsize=8.5, color=MUTED)
    trend.tick_params(axis="y", labelsize=8.5, colors=MUTED, length=0)
    trend.tick_params(axis="x", length=0)
    trend.grid(axis="y", color="#E3EAF0", linewidth=0.8)
    for spine in trend.spines.values():
        spine.set_visible(False)
    trend.legend(loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=3, frameon=False, fontsize=8.6)
    ax.text(0.045, 0.325, textwrap.fill(
            f"Winter (Dec–Feb) averages {s['winter']:.0f} across all cities — "
            f"{s['winter']/s['monsoon']:.1f}× the Jul–Aug figure of {s['monsoon']:.0f}.", 52),
            fontsize=10, color=INK, va="top", linespacing=1.45)
    ax.text(0.045, 0.185, "The average hides bad days", fontsize=12.5, fontweight="bold",
            fontfamily=SERIF, color=INK, va="center")
    ax.text(0.045, 0.14, textwrap.fill(
            f"Kolkata averages {kolkata.avg:.0f} (Moderate) yet still had "
            f"{int(kolkata.poor_days)} Poor-or-worse days — one day in five. Delhi had only "
            f"{int(delhi.clean_days)} days at Satisfactory or better all year.", 54),
            fontsize=9.6, color=MUTED, va="top", linespacing=1.5)

    # ---- decision strip
    ax = panel(fig, [0.035, 0.045, 0.93, 0.115])
    ax.add_patch(plt.Rectangle((0, 0), 0.008, 1, facecolor=MAROON, edgecolor="none",
                               transform=ax.transAxes, clip_on=False))
    ax.text(0.025, 0.80, "What this means", fontsize=14, fontweight="bold",
            fontfamily=SERIF, color=INK, va="center")
    decisions = [
        ("1. Prepare before winter", "Alerts, masks and school guidance should start in October, not on the first bad morning."),
        ("2. Report bad days, not just averages", "Put the Poor-or-worse count beside every average, or Moderate cities look safer than they are."),
        ("3. Show data quality before grading", f"{s['suspect']} records ({s['suspect_pct']:.1f}%) are flagged suspect — publish coverage with any grade, then connect the real CPCB feed."),
    ]
    for i, (head, body) in enumerate(decisions):
        x = 0.025 + i * 0.325
        ax.text(x, 0.52, head, fontsize=10.5, fontweight="bold", color=INK, va="center")
        ax.text(x, 0.36, textwrap.fill(body, 60), fontsize=8.8, color=MUTED,
                va="top", linespacing=1.4)
    fig.text(0.035, 0.018, "Source: data/aqi_daily.csv — synthetic demo feed in an API-ready schema (2025, 10 cities × 365 days). "
             "Recomputed by python/dashboard_aqi.py.", fontsize=8.4, color=MUTED)
    out = ROOT / "charts" / "dashboard.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, facecolor=BG)
    plt.close(fig)
    return out


# ------------------------------------------------------------------- HTML ---
def make_html(city, monthly_all, monthly, s):
    delhi, kolkata = city.loc["Delhi"], city.loc["Kolkata"]
    rows = ""
    for name, r in city.iterrows():
        rows += (f'<div class="bar-row"><span class="city">{name}</span>'
                 f'<span class="track"><span class="bar" style="width:{r.avg/300*100:.1f}%;'
                 f'background:{aqi_colour(r.avg)}"></span></span>'
                 f'<b>{r.avg:.0f}</b><span class="poor">{int(r.poor_days)} Poor+ days</span></div>\n')
    strip = "".join(
        f'<span style="flex:{hi-lo};background:{c}" title="{label} {lo}–{hi}">{label}</span>'
        for lo, hi, label, c in BANDS)
    # inline SVG trend (Delhi / all / Chennai), y scaled 0–300
    def pts(series):
        return " ".join(f"{30+i*44:.0f},{215-v/300*195:.0f}" for i, v in enumerate(series.values))
    labels = "".join(f'<text x="{30+i*44}" y="238" text-anchor="middle">{m}</text>'
                     for i, m in enumerate("JFMAMJJASOND"))
    svg = f"""<svg viewBox="0 0 540 250" role="img" aria-label="Monthly average AQI trend">
<rect x="8" y="10" width="88" height="205" fill="#DCE8F0"/><rect x="496" y="10" width="36" height="205" fill="#DCE8F0"/>
<polyline points="{pts(monthly['Delhi'])}" fill="none" stroke="{MAROON}" stroke-width="3"/>
<polyline points="{pts(monthly_all)}" fill="none" stroke="{SLATE_BLUE}" stroke-width="3"/>
<polyline points="{pts(monthly['Chennai'])}" fill="none" stroke="{GREEN}" stroke-width="2.5"/>
{labels}</svg>
<p class="legend"><i style="background:{MAROON}"></i>Delhi
<i style="background:{SLATE_BLUE}"></i>All 10 cities <i style="background:{GREEN}"></i>Chennai</p>"""
    page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>India AQI Tracker — synthetic demo dashboard</title>
<style>
body{{margin:0;background:{BG};color:{INK};font-family:Arial,Helvetica,sans-serif}}
main{{max-width:1180px;margin:0 auto;padding:28px 22px 36px}}
h1,h2{{font-family:"Times New Roman",Times,serif;margin:0}}
h1{{font-size:40px}} h2{{font-size:23px;margin-bottom:6px}}
.sub,.muted{{color:{MUTED}}} .sub{{margin:6px 0 18px}}
.badge{{float:right;background:#FFF4D6;border:1px solid #D9A441;color:#7A5410;
border-radius:8px;padding:10px 14px;text-align:center;font-size:12px}}
.badge b{{display:block;font-size:14px;letter-spacing:.04em}}
.kpis{{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin:16px 0}}
.card{{background:{PANEL};border:1px solid {BORDER};border-radius:10px;padding:16px 18px}}
.kpi b{{font-family:"Times New Roman",Times,serif;font-size:30px;display:block}}
.kpi span{{font-weight:bold;font-size:14px}} .kpi p{{margin:3px 0 0;color:{MUTED};font-size:12.5px}}
.grid{{display:grid;grid-template-columns:1.55fr 1fr;gap:14px}}
.bar-row{{display:grid;grid-template-columns:82px 1fr 34px 104px;align-items:center;gap:9px;margin:7px 0;font-size:14px}}
.track{{background:#EDF2F5;border-radius:4px;height:19px;position:relative}}
.bar{{display:block;height:100%;border-radius:4px}}
.poor{{color:{MUTED};font-size:12.5px}}
.strip{{display:flex;margin-top:16px;border-radius:5px;overflow:hidden;font-size:10.5px;color:#243746;text-align:center}}
.strip span{{padding:5px 0}}
svg{{width:100%;height:auto}} svg text{{font-size:12px;fill:{MUTED};font-family:Arial,sans-serif}}
.legend i{{display:inline-block;width:18px;height:4px;margin:0 6px 3px 14px}}
.decisions{{border-left:6px solid {MAROON};margin-top:14px}}
.decisions ol{{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin:8px 0 0;padding-left:20px}}
.decisions li{{font-size:13.5px;color:{MUTED};line-height:1.5}} .decisions b{{color:{INK}}}
footer{{color:{MUTED};font-size:12.5px;margin-top:16px}}
@media(max-width:820px){{.kpis,.grid,.decisions ol{{grid-template-columns:1fr}}.badge{{float:none;margin-bottom:12px}}}}
</style></head><body><main>
<div class="badge"><b>SYNTHETIC DEMO DATA</b>Not live CPCB data — do not quote as real air quality</div>
<h1>India AQI Tracker</h1>
<p class="sub">Ten cities, one demo year — ranked by average AQI, with the bad days counted separately.</p>
<section class="kpis">
<div class="card kpi"><b>{s['records']:,}</b><span>city-days</span><p>{s['cities']} cities × 365 days (2025)</p></div>
<div class="card kpi"><b>{delhi.avg:.0f}</b><span>Delhi average AQI</span><p>Poor band · {int(delhi.poor_days)} Poor-or-worse days</p></div>
<div class="card kpi"><b>{s['poor_total']:,}</b><span>Poor-or-worse days</span><p>{s['poor_pct']:.1f}% of all city-days (AQI &gt; 200)</p></div>
<div class="card kpi"><b>{s['jan']:.0f} → {s['jul']:.0f}</b><span>January → July</span><p>average AQI, all 10 cities</p></div>
</section>
<div class="grid">
<section class="card"><h2>Cities ranked by average AQI</h2>
<p class="muted">Bar colour follows the Indian AQI scale, green to maroon. Right-hand number = days above 200.</p>
{rows}<div class="strip">{strip}</div></section>
<section class="card"><h2>Winter is the problem</h2>
<p class="muted">Monthly average AQI. Shaded months are winter (Dec–Feb).</p>
{svg}
<p>Winter (Dec–Feb) averages <b>{s['winter']:.0f}</b> across all cities —
{s['winter']/s['monsoon']:.1f}× the Jul–Aug figure of {s['monsoon']:.0f}.</p>
<h2>The average hides bad days</h2>
<p class="muted">Kolkata averages {kolkata.avg:.0f} (Moderate) yet still had {int(kolkata.poor_days)}
Poor-or-worse days — one day in five. Delhi had only {int(delhi.clean_days)} days at
Satisfactory or better all year.</p></section>
</div>
<section class="card decisions"><h2>What this means</h2><ol>
<li><b>Prepare before winter.</b> Alerts, masks and school guidance should start in October, not on the first bad morning.</li>
<li><b>Report bad days, not just averages.</b> Poor-or-worse day count sits next to every city average, or Moderate cities look safer than they are.</li>
<li><b>Show data quality before grading.</b> {s['suspect']} records ({s['suspect_pct']:.1f}%) are flagged suspect — publish coverage beside any grade, then connect the real CPCB feed.</li>
</ol></section>
<footer>Source: data/aqi_daily.csv — synthetic demo feed in an API-ready schema (2025, 10 cities × 365 days).
Recomputed by python/dashboard_aqi.py.</footer>
</main></body></html>"""
    out = ROOT / "dashboard.html"
    out.write_text(page, encoding="utf-8")
    return out


# ------------------------------------------------------------------ Excel ---
def make_excel(df, city, s):
    from openpyxl import Workbook
    from openpyxl.chart import BarChart, LineChart, Reference
    from openpyxl.chart.marker import DataPoint
    from openpyxl.chart.shapes import GraphicalProperties
    from openpyxl.drawing.fill import PatternFillProperties, ColorChoice
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter

    wb = Workbook()
    thin = Side(style="thin", color=BORDER[1:])
    border = Border(left=thin, right=thin, top=thin, bottom=thin)
    title_f = Font(name="Times New Roman", size=20, bold=True, color=INK[1:])
    head_f = Font(name="Times New Roman", size=14, bold=True, color=INK[1:])
    body_f = Font(name="Arial", size=10, color=INK[1:])
    small_f = Font(name="Arial", size=9, color=MUTED[1:])
    bold_f = Font(name="Arial", size=10, bold=True, color=INK[1:])
    bg_fill = PatternFill("solid", fgColor=BG[1:])
    white = PatternFill("solid", fgColor="FFFFFF")

    # ---- Data sheet (raw rows + Month helper formula)
    ws = wb.active; ws.title = "Data"; ws.sheet_properties.tabColor = SLATE_BLUE[1:]
    cols = list(df.columns.drop("month")) + ["month"]
    ws.append(cols)
    for c in ws[1]:
        c.font = Font(name="Arial", size=10, bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor=INK[1:]); c.alignment = Alignment(horizontal="center")
    for i, row in enumerate(df.itertuples(index=False), start=2):
        vals = [row.date.date(), row.city, row.aqi, row.pm25, row.pm10, row.no2,
                row.humidity_pct, row.aqi_category, row.source, row.quality_flag,
                f"=MONTH(A{i})"]
        ws.append(vals)
    n = len(df) + 1
    for r in ws.iter_rows(min_row=2, max_row=n, max_col=11):
        for c in r:
            c.font = body_f
    ws.freeze_panes = "A2"; ws.auto_filter.ref = f"A1:K{n}"
    for col, w in zip("ABCDEFGHIJK", [12, 12, 8, 8, 8, 8, 12, 14, 38, 12, 8]):
        ws.column_dimensions[col].width = w

    # ---- City_Summary: every metric is a live formula over Data
    cs = wb.create_sheet("City_Summary"); cs.sheet_properties.tabColor = MAROON[1:]
    cs["A1"] = "City summary — all figures are formulas over the Data sheet"
    cs["A1"].font = head_f
    cs["A2"] = "Synthetic demo data (not live CPCB). Poor-or-worse = AQI > 200; Satisfactory or better = AQI ≤ 100."
    cs["A2"].font = small_f
    headers = ["City", "Days", "Average AQI", "Median AQI", "Worst day",
               "Poor-or-worse days", "Poor-or-worse %", "Satisfactory-or-better days",
               "Average PM2.5", "Suspect records"]
    cs.append([]); cs.append(headers)  # row 4
    for c in cs[4]:
        c.font = Font(name="Arial", size=10, bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor=INK[1:])
        c.alignment = Alignment(horizontal="center", wrap_text=True)
    for i, name in enumerate(city.index):  # ranked worst -> best
        r = 5 + i
        cs.cell(r, 1, name).font = bold_f
        cs.cell(r, 2, f'=COUNTIF(Data!$B$2:$B${n},$A{r})')
        cs.cell(r, 3, f'=AVERAGEIF(Data!$B$2:$B${n},$A{r},Data!$C$2:$C${n})')
        cs.cell(r, 4, f'=PERCENTILE.INC(IF(Data!$B$2:$B${n}=$A{r},Data!$C$2:$C${n}),0.5)')
        cs.cell(r, 5, f'=MAXIFS(Data!$C$2:$C${n},Data!$B$2:$B${n},$A{r})')
        cs.cell(r, 6, f'=COUNTIFS(Data!$B$2:$B${n},$A{r},Data!$C$2:$C${n},">200")')
        cs.cell(r, 7, f'=IF($B{r}=0,0,$F{r}/$B{r})')
        cs.cell(r, 8, f'=COUNTIFS(Data!$B$2:$B${n},$A{r},Data!$C$2:$C${n},"<=100")')
        cs.cell(r, 9, f'=AVERAGEIF(Data!$B$2:$B${n},$A{r},Data!$D$2:$D${n})')
        cs.cell(r, 10, f'=COUNTIFS(Data!$B$2:$B${n},$A{r},Data!$J$2:$J${n},"suspect")')
        for c in cs[r]:
            c.border = border; c.fill = white
            if c.column > 1:
                c.font = body_f; c.alignment = Alignment(horizontal="center")
        cs.cell(r, 3).number_format = "0"; cs.cell(r, 4).number_format = "0"
        cs.cell(r, 7).number_format = "0.0%"; cs.cell(r, 9).number_format = "0.0"
        # colour chip matching the dashboard bar
        cs.cell(r, 1).fill = PatternFill("solid", fgColor=aqi_colour(city.loc[name, "avg"])[1:])
    for col, w in zip("ABCDEFGHIJ", [14, 8, 13, 12, 11, 17, 15, 24, 13, 15]):
        cs.column_dimensions[col].width = w
    cs.freeze_panes = "A5"
    cs.sheet_properties.pageSetUpPr.fitToPage = True
    cs.page_setup.orientation = "landscape"; cs.page_setup.fitToWidth = 1

    # ---- Monthly sheet (formulas)
    mo = wb.create_sheet("Monthly"); mo.sheet_properties.tabColor = GREEN[1:]
    mo["A1"] = "Monthly average AQI — formulas over the Data sheet"; mo["A1"].font = head_f
    mo.append([]); mo.append(["Month", "All 10 cities", "Delhi", "Chennai"])
    for c in mo[3]:
        c.font = Font(name="Arial", size=10, bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor=INK[1:]); c.alignment = Alignment(horizontal="center")
    for m in range(1, 13):
        r = 3 + m
        mo.cell(r, 1, pd.Timestamp(2025, m, 1).strftime("%b")).font = bold_f
        mo.cell(r, 2, f'=AVERAGEIF(Data!$K$2:$K${n},{m},Data!$C$2:$C${n})')
        mo.cell(r, 3, f'=AVERAGEIFS(Data!$C$2:$C${n},Data!$B$2:$B${n},"Delhi",Data!$K$2:$K${n},{m})')
        mo.cell(r, 4, f'=AVERAGEIFS(Data!$C$2:$C${n},Data!$B$2:$B${n},"Chennai",Data!$K$2:$K${n},{m})')
        for c in mo[r]:
            c.border = border; c.fill = white
            if c.column > 1:
                c.font = body_f; c.number_format = "0"; c.alignment = Alignment(horizontal="center")
    for col, w in zip("ABCD", [12, 15, 12, 12]):
        mo.column_dimensions[col].width = w

    # ---- Dashboard sheet
    d = wb.create_sheet("Dashboard", 0); d.sheet_properties.tabColor = MAROON[1:]
    d.sheet_view.showGridLines = False
    for col in range(1, 15):
        d.column_dimensions[get_column_letter(col)].width = 11
    for r in range(1, 42):
        for c in range(1, 15):
            d.cell(r, c).fill = bg_fill
    d.merge_cells("A1:J1"); d["A1"] = "India AQI Tracker"; d["A1"].font = title_f
    d.merge_cells("A2:J2")
    d["A2"] = "Ten cities, one demo year — ranked by average AQI, with the bad days counted separately."
    d["A2"].font = Font(name="Arial", size=11, color=MUTED[1:])
    d.merge_cells("K1:N2")
    d["K1"] = "SYNTHETIC DEMO DATA" + chr(10) + "Not live CPCB data — do not quote as real air quality"
    d["K1"].font = Font(name="Arial", size=10, bold=True, color="7A5410")
    d["K1"].fill = PatternFill("solid", fgColor="FFF4D6")
    d["K1"].alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

    delhi = city.loc["Delhi"]
    kpis = [(f"{s['records']:,}", "city-days (10 cities × 365)"),
            (f"{delhi.avg:.0f}", f"Delhi avg AQI · {int(delhi.poor_days)} Poor+ days"),
            (f"{s['poor_total']:,}", f"Poor-or-worse days ({s['poor_pct']:.1f}%)"),
            (f"{s['jan']:.0f} → {s['jul']:.0f}", "January → July average")]
    for i, (big, label) in enumerate(kpis):
        col = get_column_letter(1 + i * 3)
        end = get_column_letter(3 + i * 3) if i < 3 else "N"
        d.merge_cells(f"{col}4:{end}4"); d.merge_cells(f"{col}5:{end}5")
        d[f"{col}4"] = big; d[f"{col}4"].font = Font(name="Times New Roman", size=20, bold=True, color=INK[1:])
        d[f"{col}5"] = label; d[f"{col}5"].font = small_f
        for rr in (4, 5):
            for cc in range(1 + i * 3, (4 + i * 3) if i < 3 else 15):
                d.cell(rr, cc).fill = white; d.cell(rr, cc).border = border

    d.merge_cells("A7:G7"); d["A7"] = "Cities ranked by average AQI (green-to-maroon AQI scale)"
    d["A7"].font = head_f
    d.merge_cells("H7:N7"); d["H7"] = "Winter is the problem — monthly average AQI"
    d["H7"].font = head_f

    bar = BarChart(); bar.type = "bar"; bar.style = 2; bar.legend = None
    bar.title = None; bar.height = 8.4; bar.width = 15.5
    bar.add_data(Reference(cs, min_col=3, min_row=4, max_row=14), titles_from_data=True)
    bar.set_categories(Reference(cs, min_col=1, min_row=5, max_row=14))
    bar.y_axis.scaling.min = 0; bar.y_axis.scaling.max = 300
    bar.y_axis.majorUnit = 100
    bar.y_axis.scaling.orientation = "minMax"
    bar.x_axis.scaling.orientation = "maxMin"  # worst city on top
    bar.shape = 4
    ser = bar.series[0]
    ser.dLbls = None
    pts = []
    for i, name in enumerate(city.index):
        pt = DataPoint(idx=i)
        pt.graphicalProperties = GraphicalProperties(
            solidFill=aqi_colour(city.loc[name, "avg"])[1:])
        pts.append(pt)
    ser.data_points = pts
    d.add_chart(bar, "A10")

    line = LineChart(); line.style = 2; line.title = None
    line.height = 7.0; line.width = 15.5
    line.y_axis.scaling.min = 0
    for col, colour in ((3, MAROON), (2, SLATE_BLUE), (4, GREEN)):
        line.add_data(Reference(mo, min_col=col, min_row=3, max_row=15), titles_from_data=True)
        sr = line.series[-1]
        sr.graphicalProperties.line.solidFill = colour[1:]
        sr.graphicalProperties.line.width = 32000
        sr.marker.symbol = "circle"
        sr.marker.graphicalProperties.solidFill = colour[1:]
        sr.marker.graphicalProperties.line.solidFill = colour[1:]
        sr.smooth = False
    line.set_categories(Reference(mo, min_col=1, min_row=4, max_row=15))
    d.add_chart(line, "H10")

    d.merge_cells("A25:N25"); d["A25"] = "What this means"; d["A25"].font = head_f
    decisions = [
        "1. Prepare before winter — alerts, masks and school guidance should start in October, not on the first bad morning.",
        "2. Report bad days, not just averages — Poor-or-worse day count sits next to every city average (see City_Summary).",
        f"3. Show data quality before grading — {s['suspect']} records ({s['suspect_pct']:.1f}%) are flagged suspect; publish coverage beside any grade, then connect the real CPCB feed.",
    ]
    for i, text in enumerate(decisions):
        r = 26 + i
        d.merge_cells(f"A{r}:N{r}"); d[f"A{r}"] = text; d[f"A{r}"].font = body_f
        d[f"A{r}"].alignment = Alignment(wrap_text=True, vertical="center")
        for cc in range(1, 15):
            d.cell(r, cc).fill = white
        d.cell(r, 1).border = Border(left=Side(style="medium", color=MAROON[1:]))
    d.merge_cells("A30:N30")
    d["A30"] = ("Source: Data sheet (= data/aqi_daily.csv) — synthetic demo feed in an API-ready schema, "
                "2025, 10 cities × 365 days. City_Summary and Monthly are live formulas; charts read those sheets.")
    d["A30"].font = small_f; d["A30"].alignment = Alignment(wrap_text=True)
    d.sheet_properties.pageSetUpPr.fitToPage = True
    d.page_setup.orientation = "landscape"; d.page_setup.paperSize = d.PAPERSIZE_A3
    d.page_setup.fitToWidth = 1; d.page_setup.fitToHeight = 1
    d.print_title_rows = "1:2"

    out = ROOT / "excel" / "India_AQI_Dashboard.xlsx"
    out.parent.mkdir(exist_ok=True)
    wb.save(out)
    return out


def main():
    df, city, monthly_all, monthly, s = load()
    print(f"Records {s['records']:,} | cities {s['cities']} | "
          f"Poor-or-worse {s['poor_total']:,} ({s['poor_pct']:.1f}%) | "
          f"suspect {s['suspect']} ({s['suspect_pct']:.1f}%)")
    print(city.round(1).to_string())
    print("Monthly (all cities):",
          {int(k): round(v) for k, v in monthly_all.items()})
    for path in (make_png(city, monthly_all, monthly, s),
                 make_html(city, monthly_all, monthly, s),
                 make_excel(df, city, s)):
        print("Wrote", path.relative_to(ROOT))


if __name__ == "__main__":
    main()
