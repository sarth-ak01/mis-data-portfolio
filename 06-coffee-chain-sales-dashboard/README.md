# Coffee chain sales dashboard

LinkedIn par ek Power BI sales dashboard dekha tha, waisa hi khud banana tha practice ke liye. Brand ya data copy nahi kiya — apni ek imaginary coffee chain banayi aur uska dashboard banaya.

Data 100% synthetic hai — 20,981 transactions, Jan–Dec 2025, 8 states, 5 categories. Kisi real coffee company ka data nahi hai.

## Dashboard mein kya hai

Upar KPI cards — total sales, quantity, transactions, average order, profit. Neeche mahine ke hisaab se trend, category, state, gender aur channel ke charts. Slicer lagaye hain month/category/state/gender/channel ke — filter badlo to number khud badal jate hain. `dashboard.html` khol ke try kar sakte ho, Excel wala version `excel/` mein hai jisme formula live hain.

## Jo numbers aaye

- Total sales ₹71.57 lakh, 32,219 items, average order ₹341, profit margin 53.7%.
- November sabse bada mahina (₹7.63 lakh), February sabse kam (₹4.61 lakh). Sardi/festival mein coffee zyada bikti hai, samajh aata hai.
- Coffee category hi 54.1% sales hai. Sabse zyada bikne wala Cafe Latte (₹10.20 lakh).
- Delhi sabse aage (15.9%), phir Karnataka aur Maharashtra. Top 3 states hi kareeb 45% sales.
- Gender split lagbhag barabar hai — Male 49.5%, Female 46.2%. Matlab gender ke hisaab se offer dene se pehle product level dekhna padega.
- Dine-in 44.8%, Takeaway 34.7%, Online 20.5%.

## Ek dikkat jo aayi

Pehla version mujhe khud pasand nahi aaya — bahut plain tha, rang bhi ajeeb the. Phir poora redesign kiya, coffee wale rang (espresso/cream) rakhe aur slicer sach mein kaam karne wale banaye. Numbers teeno jagah match karaye — CSV, Excel formula aur HTML — teeno ka total ₹71,56,899.70 hi aata hai.

Power BI ki asli .pbix file nahi hai mere paas, DAX measures aur banane ke steps `powerbi_dax.md` mein likhe hain. Power BI Desktop mile to wahi steps follow karke bana lunga.

TODO: store-wise comparison jodna hai, abhi state tak hi hai.
