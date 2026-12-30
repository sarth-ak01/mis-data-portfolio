# India AQI tracker — Delhi mein rehta hu, hawa dekh ke banaya

Main Delhi mein rehta hu. Sardi mein roz AQI check karte hain, lekin phone par ek number se poori baat samajh nahi aati. Is mahine pichli sardi se bura tha kya? Kitne din sach mein kharab the? Noida Delhi se behtar hai kya?

Isi liye ye project banaya — 10 shehron ki simple report card, jo aam aadmi 2 minute mein padh sake.

**Ek baat pehle saaf kar du:** abhi is folder ka data synthetic demo hai, maine khud banaya hai real wale format mein. Ye live CPCB data nahi hai, aur in numbers ko kisi sheher ki asal hawa mat samajhna. Structure aisa rakha hai ki baad mein CPCB / data.gov.in se real data jod sakun.

## Demo saal mein jo dikha

10 sheher × 365 din = 3,650 records.

- Delhi sabse kharab — average AQI 214, 365 mein se 215 din Poor ya usse bura. Poore saal sirf 7 din Satisfactory ya behtar, Good ek bhi nahi.
- Noida bhi peeche nahi — average 190, 166 kharab din. Matlab Noida jaane se hawa nahi sudhregi.
- Chennai (78) aur Bengaluru (83) sabse saaf.
- Har sheher ka sabse bura mahina Dec–Feb, sabse achha Jul–Aug (baarish wala). January ka average 187, July ka 83. Matlab taiyaari sardi se pehle karni hai, mask wagera pehle se.

Ek seekh ye mili: average number dhokha deta hai. Kolkata ka average 151 hai, sunne mein moderate lagta hai, lekin har 5 mein se 1 din Poor ya bura tha. Isliye report card mein kharab dinon ki ginti alag se di hai.

Aur data quality bhi — 74 records (2.0%) par suspect flag hai. Real version mein har grade ke saath ye bhi likhna padega ki data kitna complete tha, warna band monitor sheher ko saaf dikha dega.

Poori report cards `city_report_cards.md` mein hain, Excel aur `dashboard.html` bhi hai.

TODO: data.gov.in ki API key leke real data jodna hai. Abhi demo par hi hai, jhooth nahi bolunga.
