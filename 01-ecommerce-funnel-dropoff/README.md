# E-commerce funnel — why do people leave their cart?

In my MIS job, I usually only saw the final sales number. I kept wondering why so many people add an item to the cart and then do not buy it. This project started from that question.

The data is synthetic. I generated it myself for practice: 80,000 sessions over one year, across 6 channels and 3 devices. It is not real company data.

## What I found

The funnel looks like this: Landing 80,000 → Product View 44,869 → Add to Cart 9,152 → Checkout 6,123 → Payment 5,023 → Purchase 4,535. Overall conversion is only 5.67%.

The most surprising number was this: revenue was about ₹1.10 crore, but the value left in abandoned carts was about ₹1.17 crore. In other words, more was left behind than was actually sold.

The biggest drop was from Product View to Add to Cart, at -79.6%. That step is where the problem starts. Electronics had a conversion rate of only 4.2%, which is low. Instagram looked good at first, but its conversion was also low, at 3.8%.

## What I did

I wrote the SQL first, to calculate the funnel, and then made charts in Python. The workbook is in Excel.

## My suggestion

Send a reminder for abandoned carts. Show the delivery charge clearly at the start, because a surprise charge at checkout makes people leave. The Fashion and Home categories were doing well, so they should not be disturbed.

## What I learnt

A low overall conversion rate does not tell you where the problem is. You have to look at each step of the funnel separately.

---

## Update — 31 Dec 2026

I checked the category numbers again today. Fashion conversion was 6.8% and Home was 6.1%, while Electronics was still the weakest at 4.2%. So my suggestion stays the same: first fix the Product View to Add to Cart step, and do not disturb the categories that are already working.

Note: I rechecked the numbers above against my output files today, 31 Dec. This data is still synthetic, not real company data.
