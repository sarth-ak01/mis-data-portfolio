# Customer churn — who is likely to leave, and what should we do?

This project started with an interview question that I could not answer well: "How would you identify customers who are about to leave?" Identifying them is only half the work, so I also made an action plan by segment — who should get a message, who should get an offer, and who should not get a discount at all.

The data is synthetic: 9,000 customers and 65,485 transactions from January 2023 to December 2025. It is not real customer data, and I did not run a real campaign. The campaign numbers are what-if estimates, not results.

## Three things the data taught me

**1. The second order is the hardest.** Only 33.2% of customers buy again after the first month. After that, the curve becomes flat. It is easier to bring a new customer back for a second order than to win back an old one.

**2. Churn depends a lot on the plan.** Annual plan churn was 17.8%, while monthly plan churn was 42.8%. My guess is that annual customers have already paid, so they are more committed.

**3. Champions should not get a discount.** I divided customers using RFM. Champions are 17% of customers and give 38% of revenue, so giving them a discount would only reduce the margin. "At Risk" customers are 22% and give only 7.6% of revenue. A small push may help them, but it is not worth spending too much on them.

## What I would do

I would run three small tests: a personal message and 15% off for At Risk customers, a small loyalty benefit for Champions with no discount, and a reminder to monthly customers to move to an annual plan. I estimated the cost and return in Excel. These are estimates, not actual results.

## What I learnt

A churn percentage on its own is not useful. You need to see which segment is leaving and how much revenue that segment brings.
