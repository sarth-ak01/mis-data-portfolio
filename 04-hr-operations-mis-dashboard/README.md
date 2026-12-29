# HR & Operations MIS Dashboard

Personal portfolio project by **Sarthak Kashyap** — synthetic data, clearly labelled. Excel / Power BI-ready + Python.

## What it shows
- Employee master: **360 employees**, department/location/level, joining & exit dates, status
- Monthly operations by department (Jan–Dec 2025): headcount, attendance %, productivity score, tasks, SLA %, overtime
- KPIs: Active **307**, Exited **53**, Attrition **14.7%**, Avg attendance **92.6%**, Avg productivity **83.5**, SLA met **92.0%**

## Files
- `data/HR_Operations_MIS_Dashboard.xlsx` — KPI_Summary, Employees_PowerBI_Ready, Monthly_Operations, Dept_Attrition, Monthly_Trend
- `data/hr_employees_synthetic.csv`, `data/hr_monthly_operations_synthetic.csv`
- `analysis.py` — pandas summary (verified by running)
- `charts/` — attrition by department, monthly trend

## Power BI build steps
1. Get Data → Excel/CSV (both tables), relate on department.
2. Slicers: Department, Location, Month, Status.
3. Visuals: KPI cards, attrition bar, attendance/productivity/SLA line, headcount by dept/location.
4. DAX measures:
```dax
Total Employees = COUNTROWS(Employees)
Active Employees = CALCULATE([Total Employees], Employees[status]="Active")
Exited Employees = CALCULATE([Total Employees], Employees[status]="Exited")
Attrition % = DIVIDE([Exited Employees],[Total Employees])
Avg Attendance % = AVERAGE(Monthly[attendance_pct])
Avg Productivity = AVERAGE(Monthly[avg_productivity_score])
SLA Met % = AVERAGE(Monthly[sla_met_pct])
```
## Excel steps
Insert PivotTable from Employees table → Rows: department, Columns: status, Values: employee count; add slicers; conditional-format attrition %.

## Resume bullet (truthful)
- Built an HR & Operations MIS dashboard (Excel/Power BI-ready data + Python) tracking attrition, attendance, productivity and SLA across 6 departments on a 360-employee synthetic dataset, with DAX measures and PivotTable/slicer design.
