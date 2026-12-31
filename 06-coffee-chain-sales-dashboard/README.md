# Coffee chain sales dashboard

I saw a Power BI sales dashboard on LinkedIn and wanted to build something similar myself for practice. I did not copy any brand or data. I created an imaginary coffee chain and built its dashboard.

The data is 100% synthetic: 20,981 transactions from January to December 2025, across 8 states and 5 categories. It is not data from any real coffee company.

## What is in the dashboard

At the top are KPI cards for total sales, quantity, transactions, average order and profit. Below them are charts by month, category, state, gender and channel. I added slicers for month, category, state, gender and channel, so the numbers change when the filters change. You can open `dashboard.html` to try it. The Excel version is in `excel/`, with live formulas.

## The numbers

- Total sales were ₹71.57 lakh, with 32,219 items, an average order of ₹341 and a profit margin of 53.7%.
- November was the biggest month, at ₹7.63 lakh, and February was the lowest, at ₹4.61 lakh. More coffee in winter and during festivals makes sense to me.
- The Coffee category alone was 54.1% of sales. The best-selling item was Cafe Latte, at ₹10.20 lakh.
- Delhi was first, at 15.9%, followed by Karnataka and Maharashtra. The top 3 states together made up about 45% of sales.
- The gender split was almost equal: Male 49.5% and Female 46.2%. So before making gender-based offers, I would need to look at the product level.
- Dine-in was 44.8%, Takeaway 34.7% and Online 20.5%.

## One problem I faced

I did not like the first version myself. It was too plain and the colours looked odd. I redesigned it fully, used coffee colours (espresso and cream), and made the slicers actually work. I matched the numbers in all three places — the CSV, the Excel formulas and the HTML — and the total is ₹71,56,899.70 in each.

I do not have a real Power BI .pbix file. The DAX measures and build steps are written in `powerbi_dax.md`. When I get Power BI Desktop, I will follow the same steps to build it.

TODO: add a store-wise comparison. At present, it only goes down to state level.
