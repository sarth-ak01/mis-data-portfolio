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

TODO: checkout step ko payment method ke hisaab se todna hai, abhi nahi kiya.
