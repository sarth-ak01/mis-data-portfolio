# E-commerce funnel — log cart chhod ke kyun jaate hain?

Meri MIS job mein mujhe sirf final sales number dikhta tha. Hamesha sochta tha, itne log cart mein item daalte hain, phir kharidte kyun nahi? Isi sawal se ye project banaya.

Data synthetic hai, practice ke liye khud generate kiya — 80,000 sessions, ek saal, 6 channels, 3 devices. Real company ka data nahi hai.

## Jo mila

Funnel aisa hai: Landing 80,000 → Product View 44,869 → Add to Cart 9,152 → Checkout 6,123 → Payment 5,023 → Purchase 4,535. Matlab conversion sirf 5.67%.

Sabse shocking number ye tha — revenue kareeb ₹1.10 crore, lekin cart mein chhoda hua value kareeb ₹1.17 crore. Matlab jo gaya, vo kamaye hue se zyada hai.

Pehle mujhe laga mobile checkout kharab hoga. Data dekhne par aadha sach nikla:
- Mobile par log product page tak hi kam pahuchte hain — 53.75% vs desktop 62.38%. Mobile conversion 5.23%, desktop 6.86%.
- Social se aane wale log sirf 44.26% product dekhte hain, Email wale 65.67%. Social conversion 3.77%, Email 7.25%. Matlab Social traffic zyada laane se fayda nahi, intent hi kam hai.
- View se Cart har jagah kareeb 20% hai. Ye step sab jagah weak hai, kisi ek jagah broken nahi.
- Aadhe cart kabhi buy hi nahi karte — 9,152 cart mein se 4,535 purchase.

## Meri galti / seekh

Shuru mein main sirf conversion rate dekh raha tha. Baad mein samjha step-by-step todna padta hai, warna pata hi nahi chalta leak kahan hai. Aur ek cheez — test chalane ka socha to pata chala roz ~219 sessions par chhota improvement pakadne mein 58–125 din lagenge. Isliye ek time par ek hi test, pehle mobile wala.

## Agar real company hoti to pehle kya karta

Pehle mobile landing par product + price + delivery upar dikhata, phir cart reminder (bina discount ke pehle). Naya traffic baad mein — leaking bucket mein paani daalne ka matlab nahi.

Tools: SQL queries `sql/` mein, Python cleaning ke liye, Excel dashboard `excel/` mein, `dashboard.html` khol ke visual dekh sakte ho. Power BI DAX practice `powerbi_dax.md` mein hai.

## 31 Dec 2026 update — category ya region ki galti hai kya?

Aaj ek aur sawal check kiya jo pehle chhod diya tha: kahin leak kisi ek category ya ek region mein to nahi hai? Agar Fashion hi kharab hota to fix bhi Fashion page par hota, poori site par nahi.

Jawab: nahi. Saari 6 categories mein product view 55.47%–56.48% ke beech hai aur conversion 5.42% (Grocery) se 5.89% (Beauty) tak — matlab lagbhag same. Regions mein bhi yahi haal hai, product view har jagah kareeb 56%, conversion 5.52%–5.94%. Ek chhoti si cheez alag dikhi: East se North ke muqable sessions kam aate hain (9,696 vs 23,984) lekin revenue per session sabse zyada hai, ₹150.4, jabki North mein ₹132.4 hai. Dono baatein hain — East mein conversion bhi sabse zyada hai (5.94%, North 5.61%) aur order value bhi zyada hai (₹2,532 vs ₹2,360).

Isse mera pehle wala conclusion aur pakka ho gaya: problem category ya region ki nahi hai, device aur channel ki hai. Mobile par product view 53.75% aur Social par 44.26% — ye gap category wale gap se kahin bada hai. To agar real company hoti to main category-wise page redesign par paisa nahi lagata; pehle mobile landing aur Social landing page fix karta, kyunki leak wahin hai.

Ek imaandari wali baat: data synthetic hai, isliye category/region ka itna flat hona shayad mere data generation ka asar bhi ho sakta hai — real data mein categories mein zyada farak hota hai. Ye check karna phir bhi zaroori tha, warna main galat jagah fix dhoondhta rehta.

Numbers `python/category_region_check.py` se nikale, output `data/by_category.csv` aur `data/by_region.csv` mein hai, SQL version `sql/03_category_region_check.sql` mein.

TODO: checkout step ko payment method ke hisaab se todna hai, abhi nahi kiya.
