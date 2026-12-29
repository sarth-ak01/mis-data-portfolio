"""Sales forecasting & KPI alerts (synthetic daily CSV). Run: python forecast_and_alerts.py
Method: 7/28-day moving average + linear trend (numpy polyfit), next-30-day forecast.
Alerts: sales < 90% target, day drop > 20%, returns spike. No external API needed;
swap data/daily_sales_synthetic.csv with a web/CSV export in same format."""
import pandas as pd, numpy as np, os
df=pd.read_csv("data/daily_sales_synthetic.csv",parse_dates=["date"])
df["ma7"]=df.sales.rolling(7).mean(); df["ma28"]=df.sales.rolling(28).mean()
x=np.arange(len(df)); coef=np.polyfit(x,df.sales,1)
future=pd.date_range(df.date.max()+pd.Timedelta(days=1),periods=30)
fc=pd.DataFrame({"date":future,"forecast_sales":np.polyval(coef,np.arange(len(df),len(df)+30)).round(0)})
# weekday seasonality factor from history
dow=df.groupby(df.date.dt.dayofweek).sales.mean()/df.sales.mean()
fc["forecast_sales"]=(fc.forecast_sales*fc.date.dt.dayofweek.map(dow)).round(0)
os.makedirs("output",exist_ok=True); fc.to_csv("output/forecast_next_30_days.csv",index=False)
df["achievement_pct"]=(df.sales/df.target*100).round(1)
df["dod_pct"]=(df.sales.pct_change()*100).round(1)
alerts=[]
for _,r in df.iterrows():
    if r.achievement_pct<90: alerts.append((r.date.date(),"LOW_ACHIEVEMENT",f"{r.achievement_pct}% of target"))
    if pd.notna(r.dod_pct) and r.dod_pct<-20: alerts.append((r.date.date(),"SHARP_DROP",f"{r.dod_pct}% day-on-day"))
    if r.returns>50: alerts.append((r.date.date(),"RETURNS_SPIKE",f"{int(r.returns)} returns"))
al=pd.DataFrame(alerts,columns=["date","alert","detail"]); al.to_csv("output/kpi_alerts.csv",index=False)
print(f"Rows {len(df)} | Total sales Rs {df.sales.sum():,.0f} | Avg daily Rs {df.sales.mean():,.0f}")
print(f"Forecast next 30d total Rs {fc.forecast_sales.sum():,.0f} | Alerts {len(al)}")
print(al.alert.value_counts().to_string())
