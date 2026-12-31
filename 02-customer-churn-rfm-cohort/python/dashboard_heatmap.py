"""Warm cohort-heatmap dashboard. Recomputes every number from data/*.csv.
Synthetic practice data - not real customers."""
import pandas as pd, numpy as np, json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib.colors import LinearSegmentedColormap

plt.rcParams["font.family"]="Liberation Sans"  # Arial-metric, common human font
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tx = pd.read_csv(f"{ROOT}/data/transactions.csv", parse_dates=["order_date"])
rf = pd.read_csv(f"{ROOT}/data/rfm_segments.csv")
assert len(tx) == 65485 and rf.customer_id.nunique() == 9000

first = tx.groupby("customer_id").order_date.min().rename("first")
tx = tx.join(first, on="customer_id")
tx["cohort"] = tx["first"].dt.to_period("M")
tx["age"] = (tx.order_date.dt.year - tx["first"].dt.year) * 12 + (tx.order_date.dt.month - tx["first"].dt.month)
sizes = tx.groupby("cohort").customer_id.nunique()
act = tx.groupby(["cohort", "age"]).customer_id.nunique().unstack()
ret = act.div(sizes, axis=0) * 100
# show cohorts with a full year observable-ish, recent enough to read
show = ret.loc["2024-01":"2025-06", 0:11]
month1 = ret[1].mean()
seg = rf.groupby("segment").agg(n=("customer_id","count"), mon=("monetary","sum"),
        freq=("frequency","mean"), rec=("recency_days","median")).reindex(
        ["Champions","Loyal","New / Promising","Needs Attention","At Risk","Dormant / Lost"])
seg["share"] = seg.mon / seg.mon.sum() * 100
champ = seg.loc["Champions"]; atrisk = seg.loc["At Risk"]; dormant = seg.loc["Dormant / Lost"]
print(f"customers 9000 tx {len(tx)} month1 retention {month1:.1f}%")
print(seg.round(1).to_string())

BG="#FFF4E0"; INK="#3B2314"; MUT="#8A6A4F"
fig = plt.figure(figsize=(16,10), dpi=150); fig.patch.set_facecolor(BG)
ax = fig.add_axes([0,0,1,1]); ax.axis("off"); ax.set_xlim(0,1600); ax.set_ylim(0,1000)
ax.text(50,945,"WHO STAYS, WHO DRIFTS AWAY?",fontsize=30,weight="bold",color=INK,family="Liberation Serif")
ax.text(50,908,"Customer churn  •  RFM segments + cohort retention  •  9,000 customers, 65,485 orders (Jan 2023–Dec 2025)",
        fontsize=13.5,color=MUT)
ax.text(1550,945,"SYNTHETIC DATA",fontsize=12,weight="bold",color="white",ha="right",
        bbox=dict(boxstyle="round,pad=0.45",fc="#B5462A",ec="none"))

# heatmap panel
ax.add_patch(FancyBboxPatch((40,175),900,695,boxstyle="round,pad=0,rounding_size=18",fc="white",ec="#E8CBA3",lw=2))
ax.text(70,838,"Cohort retention — % of first-order customers who ordered again",fontsize=15,weight="bold",color=INK)
ax.text(70,812,"Each row = customers whose first order was that month. Darker = more came back.",fontsize=11.5,color=MUT)
cmap = LinearSegmentedColormap.from_list("warm",["#FFF1D6","#F6C453","#E8833A","#B5462A","#6E1E2B"])
vals = show.values; rows,cols = vals.shape
x0,y0,cw,ch = 150,262,64,28
for i in range(rows):
    ax.text(x0-10,y0+(rows-1-i)*ch+ch/2,str(show.index[i]),fontsize=9.5,color=MUT,ha="right",va="center")
    for j in range(cols):
        v=vals[i,j]
        if np.isnan(v): continue
        c=cmap(min(v,60)/60)
        ax.add_patch(FancyBboxPatch((x0+j*cw,y0+(rows-1-i)*ch),cw-3,ch-3,
                     boxstyle="round,pad=0,rounding_size=5",fc=c,ec="none"))
        ax.text(x0+j*cw+cw/2-1,y0+(rows-1-i)*ch+ch/2-1,f"{v:.0f}",fontsize=8.5,ha="center",va="center",
                color="white" if v>38 else INK,weight="bold" if j==1 else "normal")
for j in range(cols):
    ax.text(x0+j*cw+cw/2,y0-22,f"M{j}",fontsize=9.5,color=MUT,ha="center")
ax.text(70,212,f"Only {month1:.1f}% order again in month 1 on average — the second order is the hardest step.",fontsize=11,color=INK,weight="bold")
ax.text(70,192,"Newer cohorts retain better; that is a synthetic-data pattern, noted honestly.",fontsize=10.5,color=MUT)

# segment blocks right
ax.text(985,838,"RFM segments — who is worth what",fontsize=15,weight="bold",color=INK)
colors={"Champions":"#6E1E2B","Loyal":"#B5462A","New / Promising":"#E8833A",
        "Needs Attention":"#F6C453","At Risk":"#7A9B76","Dormant / Lost":"#C9B8A3"}
y=800
for name,r in seg.iterrows():
    h=max(78,58+ r.share*1.05)
    ax.add_patch(FancyBboxPatch((985,y-h),565,h-8,boxstyle="round,pad=0,rounding_size=14",
                 fc=colors[name],ec="none"))
    tc="white" if name!="Needs Attention" else INK
    ax.text(1010,y-32,name,fontsize=15,weight="bold",color=tc)
    ax.text(1525,y-32,f"{r.share:.1f}% of value",fontsize=14,weight="bold",color=tc,ha="right")
    ax.text(1010,y-h+16,f"{int(r.n):,} customers  •  Rs {r.mon/1e7:.2f} cr  •  avg {r.freq:.1f} orders  •  {int(r.rec)} days quiet",
            fontsize=10.5,color=tc)
    y-=h+6

ax.add_patch(FancyBboxPatch((40,45),1510,115,boxstyle="round,pad=0,rounding_size=18",fc=INK,ec="none"))
ax.text(70,128,"What I would do first",fontsize=15,weight="bold",color="#F6C453")
ax.text(70,92,f"Win back At Risk ({int(atrisk.n):,} customers, avg {atrisk.freq:.1f} past orders, quiet for ~{int(atrisk.rec)} days) before spending on Dormant ({int(dormant.n):,}, only {dormant.share:.1f}% of value).",
        fontsize=12.5,color="white")
ax.text(70,64,f"Champions are {champ.n/90:.1f}% of customers but {champ.share:.1f}% of value — give early access and referrals, not discounts that eat margin.",
        fontsize=12.5,color="white")
fig.savefig(f"{ROOT}/charts/dashboard.png",facecolor=BG)
print("saved charts/dashboard.png")

# HTML twin
cells=""
for i,co in enumerate(show.index):
    cells+=f"<tr><th>{co}</th>"
    for j in range(12):
        v=vals[i,j]
        if np.isnan(v): cells+="<td class='na'></td>"
        else:
            t=min(v,60)/60
            cells+=f"<td style='background:rgba(181,70,42,{0.12+0.88*t:.2f});color:{'white' if v>38 else '#3B2314'}'>{v:.0f}</td>"
    cells+="</tr>"
blocks=""
for name,r in seg.iterrows():
    blocks+=f"<div class='seg' style='background:{colors[name]}'><b>{name}</b><span>{r.share:.1f}% of value</span><small>{int(r.n):,} customers • Rs {r.mon/1e7:.2f} cr • avg {r.freq:.1f} orders • median {int(r.rec)} days quiet</small></div>"
html=f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Who stays, who drifts away?</title>
<style>body{{font-family:Georgia,'Times New Roman',serif;background:#FFF4E0;color:#3B2314;margin:0;padding:32px}}
h1{{margin:0}} .sub{{color:#8A6A4F}} .badge{{background:#B5462A;color:#fff;padding:4px 10px;border-radius:12px;font-size:12px}}
.grid{{display:grid;grid-template-columns:1.5fr 1fr;gap:24px;margin-top:24px}} .card{{background:#fff;border:2px solid #E8CBA3;border-radius:18px;padding:20px}}
table{{border-collapse:separate;border-spacing:3px;font-family:Arial,Calibri,sans-serif;font-size:12px}} td,th{{padding:6px 8px;border-radius:5px;text-align:center}} .na{{background:#f3e7d3}}
.seg{{color:#fff;border-radius:14px;padding:14px;margin-bottom:10px;display:flex;flex-wrap:wrap;gap:8px;justify-content:space-between}}
.seg small{{width:100%}} .decision{{background:#3B2314;color:#fff;border-radius:18px;padding:20px;margin-top:24px}} .decision b{{color:#F6C453}}</style></head>
<body><span class="badge">SYNTHETIC DATA</span><h1>Who stays, who drifts away?</h1>
<p class="sub">Customer churn • RFM segments + cohort retention • 9,000 customers, 65,485 orders (Jan 2023–Dec 2025)</p>
<div class="grid"><div class="card"><h2>Cohort retention (%)</h2><p>Each row = customers whose first order was that month. Darker = more came back. Only {month1:.1f}% order again in month 1 on average.</p>
<table><tr><th>Cohort</th>{''.join(f'<th>M{j}</th>' for j in range(12))}</tr>{cells}</table></div>
<div><h2>RFM segments — who is worth what</h2>{blocks}</div></div>
<div class="decision"><b>What I would do first</b><p>Win back At Risk ({int(atrisk.n):,} customers, avg {atrisk.freq:.1f} past orders, quiet ~{int(atrisk.rec)} days) before spending on Dormant ({int(dormant.n):,}, only {dormant.share:.1f}% of value). Champions are {champ.n/90:.1f}% of customers but {champ.share:.1f}% of value — early access and referrals, not discounts.</p></div>
</body></html>"""
open(f"{ROOT}/dashboard.html","w").write(html)
json.dump({"month1_retention":round(float(month1),1),
 "segments":{k:{"customers":int(v.n),"value_share":round(float(v.share),1)} for k,v in seg.iterrows()}},
 open("/tmp/churn_numbers.json","w"),indent=1)
print("saved dashboard.html")
