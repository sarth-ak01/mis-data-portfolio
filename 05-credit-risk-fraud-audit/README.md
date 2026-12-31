# Credit Risk & Fraud Audit

My background is in accounts and finance, so I wanted to understand how a
lender might spot risky loans — and how a simple accuracy number can mislead
you. This project audits a risk score and a fraud flag instead of just
reporting how "accurate" they look.

**The data is fully synthetic.** I invented all 30,000 loans in
`data/loans.csv`. This is not real bank data, I have not worked in a bank,
and nothing here can be used to decide whether anyone should get a loan.

![Credit Risk & Fraud Audit dashboard](charts/dashboard.png)

## The lesson I took away: accuracy lies

At first I was pleased with a high accuracy score. Then I worked it out:
87.89% of these loans do not default, so a useless rule that says "nobody
will default" is already 87.89% accurate — and catches nothing. The review
threshold I studied (flag every loan with risk score ≥ 0.20) scores only
80.7% accuracy, but it actually catches defaults. That is the number that
matters here, not accuracy.

## What I found (every number recomputed from `data/loans.csv`)

- **30,000 loans, 3,633 defaults — a 12.11% default rate.** Only 113 loans
  (0.38%) carry a fraud flag.
- **Risk concentrates in one corner of the matrix.** Loans with a credit
  score below 600 and an EMI burden above 40% of income defaulted at
  **53.1%** (354 loans). At the other corner — score 750+ and EMI burden
  ≤10% — the rate is **2.4%** (2,122 loans). Both credit score and EMI
  burden matter; neither one alone tells the whole story.
- **One field needs checking before it is trusted.** The ">40% EMI burden"
  column includes 1,249 loans where the EMI burden is above 100% of income
  (56.3% of those defaulted). In real data I would ask how that field is
  calculated before building anything on it.
- **The risk score ranks loans well.** Default rate rises in every score
  band, from 5.1% (score <0.05, 10,179 loans) to 59.9% (score 0.40+,
  1,538 loans). But the score is not a probability: a score of 0.30 does
  not mean a 30% chance of default.
- **The 0.20 threshold is a trade-off, not an answer.** It flags 5,766
  loans (19.2%) for review, catches 1,802 of the 3,633 defaults
  (49.6% recall) at 31.3% precision — so there are 3,964 false alarms,
  about 2.2 for every default caught, and 1,831 defaults still slip
  through. Lower the threshold to 0.10 and recall rises to 74.7%, but
  13,817 loans — nearly half the portfolio — land in the review queue.
  I kept 0.20 as a learning example, not because it is "best": choosing a
  real threshold needs the cost of a missed default versus a wasted
  review, and I do not have that data.
- **The fraud flag does not separate risk in this data.** Flagged loans
  defaulted at 10.6% (12 of 113) versus 12.1% for everyone else. Whatever
  the flag is picking up, it is not default risk here.
- **A fairness check I would run on real data.** Self-employed borrowers
  are flagged at 24.9% versus 17.0% for salaried borrowers, while their
  default rates are 14.5% versus 11.3%. The data is synthetic, so I am
  not drawing a fairness conclusion — just noting what I would check.

## How to check my numbers

- `python/dashboard_risk.py` — recomputes everything from `data/loans.csv`,
  prints the verification figures, and rebuilds the dashboard image, the
  HTML page and the Excel workbook.
- `dashboard.html` — the same dashboard as a web page.
- `excel/Credit_Risk_Dashboard.xlsx` — Dashboard sheet with the risk matrix
  (conditional formatting), native Excel charts and a decision strip;
  Calculations sheet where every figure is a live formula; Data sheet with
  all 30,000 synthetic loans.
- `sql/` — the audit queries behind the summary checks.
- `powerbi_dax.md` — the DAX measures I would use to rebuild this in
  Power BI.
- `model_card_and_audit.md` — model card and audit notes.

## Limitations I am aware of

- Synthetic data, invented by me — patterns here prove nothing about real
  borrowers.
- No dates in the data, so I cannot check whether the score gets worse
  over time.
- No cost data, so no threshold can be called optimal.
- The EMI-burden field has values above 100% of income that need explaining
  before the matrix's last column can be trusted at face value.
