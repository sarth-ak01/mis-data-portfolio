import pandas as pd
df=pd.read_csv('data/aqi_daily.csv',parse_dates=['date'])
print(df.groupby('city').aqi.agg(['mean','max']).sort_values('mean',ascending=False).round(1))
# Production: replace CSV with CPCB/OpenAQ API pull, validate schema, log coverage.
