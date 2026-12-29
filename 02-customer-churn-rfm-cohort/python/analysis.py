import pandas as pd
rfm=pd.read_csv('data/rfm_segments.csv')
print(rfm.groupby('segment').agg(customers=('customer_id','count'),revenue=('monetary','sum')).sort_values('revenue',ascending=False))
