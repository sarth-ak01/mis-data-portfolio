import pandas as pd
t=pd.read_csv('data/forecast_holdout.csv')
print('Holdout MAPE %',round((t.error.abs()/t.sales).mean()*100,2))
d=pd.read_csv('data/daily_sales.csv'); print('Total sales',d.sales.sum())
