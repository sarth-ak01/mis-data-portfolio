"""HR & Operations MIS analysis (synthetic data). Run: python analysis.py"""
import pandas as pd
emp=pd.read_csv("data/hr_employees_synthetic.csv")
mon=pd.read_csv("data/hr_monthly_operations_synthetic.csv")
print("Attrition %:", round((emp.status=="Exited").mean()*100,1))
print(emp.groupby(["department","status"]).size().unstack(fill_value=0))
print(mon.groupby("month")[["attendance_pct","avg_productivity_score","sla_met_pct"]].mean().round(1))
