import pandas as pd
df=pd.read_csv('data/loans.csv')
print('Default %',round(df.defaulted.mean()*100,2))
for th in [.1,.2,.3]:
 pred=df.risk_score>=th; tp=((pred)&(df.defaulted==1)).sum(); print(th,'precision',round(tp/pred.sum()*100,1),'recall',round(tp/df.defaulted.sum()*100,1))
