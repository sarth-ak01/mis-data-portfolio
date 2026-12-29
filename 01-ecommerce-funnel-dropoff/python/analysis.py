import pandas as pd
df=pd.read_csv('data/sessions.csv',parse_dates=['date'])
print('Sessions',len(df),'Conversion %',round(df.purchased.mean()*100,2))
print(df.groupby('channel').agg(sessions=('session_id','count'),conversion=('purchased','mean'),revenue_lost=('revenue_lost','sum')).round(3))
print('Revenue lost',df.revenue_lost.sum())
