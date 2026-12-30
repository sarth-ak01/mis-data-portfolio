# Retail sales forecasting — mera sabse bada project

Ye mera sabse bada project hai. 90,000 transactions, 25 stores, 120 products, 2 saal ka data (2024–2025). Data synthetic hai, practice ke liye banaya tha — kisi real store chain ka data nahi hai.

Main end-to-end MIS kaam seekhna chahta tha: data saaf karna, SQL se KPI nikaalna, Excel dashboard, phir forecast. Isliye isko Monday morning wali briefing ki tarah likha hai — jaise operations team ko batana ho ki is hafte kahan dhyaan dein.

## Pehle ek data wali gadbad, jo mujhe khud mili

Reconcile karte time pata chala do sales numbers aapas mein match nahi karte. Transactions jodo to 2 saal ki sales ₹36.35 crore, daily file mein ₹40.90 crore — 12.5% zyada. Margin ke rupees dono mein same hain. Matlab ek file mein sales column galat scale par hai.

Isliye maine dono ko alag rakha: store/SKU ke faisle transactions par, forecast daily series par. Dono ko mix nahi kiya. Interview mein ye baat main khud batata hu — galti chhupane se achha hai pehle din se saaf rakho.

## Jo samajh aaya

- Saare stores lagbhag ek jaise hain — top store ₹1.503 crore, bottom ₹1.386 crore. Real chain mein aisa nahi hota, ye synthetic data ki pehchan hai. Phir bhi store 23 par dhyaan dena chahiye: sabse kam sales, sabse zyada stockout (4.32%, chain average 3.62%).
- Grocery sabse badi category hai, sales ka 34.1%. Fashion aur Beauty ka margin sabse achha (kareeb 30.5%), Home ka sabse kam 23.8%.
- Top 20 SKU hi 44.2% sales laate hain. Matlab availability paisa dekh ke protect karo, shelf quantity units dekh ke.
- Discount dene se units nahi badhe is data mein — margin 32.7% se gir ke 15.9% ho gaya 20% discount par, units per transaction wahi 3.20. Discount week ko jawab dena padega ki margin ke badle mila kya.

## Forecast aur meri sabse badi galti

Pehle version mein maine same data par train bhi kiya aur test bhi — result bahut achha dikha, jo jhooth tha. Phir last 90 din alag rakh ke test kiya (holdout). Tab asal number aaya: daily MAPE 11.85%, weekly kareeb 6.1%.

Matlab weekly planning ke liye forecast theek hai, roz ke exact number ke liye nahi. Festival, promotion ya store band ho to forecast par bharosa mat karo — vo sab training data mein hai hi nahi.

Files: SQL `sql/` mein, Excel dashboard `excel/` mein, `dashboard.html` visual hai, detail `store_ops_playbook.md` mein.

TODO: daily file ko transactions se dobara banana hai taaki dono sales ek ho jayein. Abhi pending hai.
