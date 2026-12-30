# Customer churn — kaun jaane wala hai, aur uske liye karna kya hai?

Ye project ek interview sawal se shuru hua tha jiska jawab main achhe se nahi de paya tha: "Jo customers chhod ke jaane wale hain, unhe kaise pehchanoge?" Sirf pehchanna aadha kaam hai, isliye maine segment ke hisaab se action plan bhi banaya — kisko message jaye, kisko offer mile, kisko bilkul discount na mile.

Data synthetic hai — 9,000 customers, 65,485 transactions (Jan 2023–Dec 2025). Real customer data nahi hai, koi real campaign bhi nahi chalaya. Campaign wale numbers what-if hain, result nahi.

## Teen baatein jo data ne sikhayi

**1. Dusra order hi sabse mushkil hai.** Pehle mahine ke baad sirf 33.2% customers dobara kharidte hain. Uske baad curve flat ho jati hai. Matlab naye customer ko dusri baar lana, purane ko win-back karne se zyada important hai.

**2. Thode se log hi paisa laate hain.** Champions segment — 2,265 customers (25.2%) — kul value ka 48.6% laata hai, kareeb ₹4.37 crore. Loyal mila lo to aadhe se kam customers 73.5% value de rahe hain. Meri note to self: Champions ko discount mat do, early access ya referral do, warna apni hi margin khaoge.

**3. Jaane wale pehle dikh jate hain.** At Risk wale 1,100 customers pehle regular kharidte the (average 8.1 orders), phir chup ho gaye — median 165 din se order nahi. Inhi ko win-back karna sabse faydemand hai. Dormant segment sabse bada hai (2,500 log) lekin value sirf 8.7% — unpar zyada kharcha karna bekaar hai.

Ek hisaab bhi lagaya: agar At Risk ke 10% log ek order aur kar dein to kareeb ₹1,41,653 gross banta hai. Ye assumption hai, guarantee nahi — script `python/retention_scenarios.py` mein assumptions upar saaf likhi hain.

## Kaise banaya

RFM scoring SQL mein (`sql/01_rfm_cohort.sql`, CTE aur NTILE use kiya), cohort retention bhi wahi hai. Excel dashboard aur `dashboard.html` visual ke liye. Poora action plan `crm_action_plan.md` mein hai.

Shuru mein cohort wala hisaab galat kar raha tha — jo cohort abhi chhota hai use 0% count kar raha tha. Baad mein theek kiya, ab sirf utne hi mahine count hote hain jitne observe ho sakte hain.

TODO: segment ke hisaab se Excel mein alag sheet banana hai taaki CRM team seedha list nikaal sake.
