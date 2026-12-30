# Credit risk & fraud audit — finance background se aaya project

Mera background accounts/finance ka hai, isliye loan default wala topic mujhe interesting laga. Samajhna tha ki bank risk kaise check karta hai, aur simple accuracy kab dhokha deti hai.

Data poora synthetic hai — 30,000 loans maine khud banaye. Real bank data nahi hai, maine bank mein kaam bhi nahi kiya. Ye sirf learning project hai, isse kisi ko loan dena ya na dena decide nahi ho sakta.

## Meri sabse badi seekh: accuracy jhooth bolti hai

Shuru mein main high accuracy dekh ke khush ho gaya tha. Phir samjha — is data mein 87.89% loans achhe hain, to "koi default nahi karega" bolne wala bekaar rule bhi 87.89% accurate dikhega. Asli kaam ka threshold (0.20) sirf 80.7% accuracy deta hai, lekin vo sach mein default pakadta hai.

## Numbers jo check kiye

- 30,000 loans mein 3,633 default — 12.11% default rate. Fraud flag sirf 113 (0.38%).
- Threshold 0.20 par 5,766 loans review ke liye flag hote hain. Unme 1,802 asal default pakde jate hain, lekin 3,964 false alarm bhi hain — matlab har sahi pakde default ke peeche kareeb 2 galat alarm. Aur aadhe default phir bhi choot jate hain.
- Threshold kam karo to zyada pakdega lekin team par load badh jayega — 0.10 par aadha portfolio flag ho jata hai. Isliye 0.20 ko main "best" nahi kehta, bas seekhne ke liye chuna tha. Asal faisle ke liye cost ka data chahiye jo mere paas hai hi nahi.
- Risk score ranking to sahi karta hai (score badha to default rate 5.14% se 59.95% tak gaya), lekin score ko "default ki probability" mat samjho — number us hisaab se match nahi karta.
- Self-employed log zyada flag hue (24.95%) salaried ke muqable (16.98%). Synthetic data hai isliye isse koi fairness wala nateeja nahi nikaal sakta, bas note kar liya ki real mein ye check karna padega.

Saare summary numbers maine `data/loans.csv` se dobara compute karke verify kiye, queries `sql/02_audit_checks.sql` mein hain. Detail `model_card_and_audit.md` mein, dashboard `dashboard.html` mein.

TODO: date column hota to time ke hisaab se bhi check karta ki score purana to nahi pad gaya. Data mein date hai hi nahi, ye kami note kar li hai.
