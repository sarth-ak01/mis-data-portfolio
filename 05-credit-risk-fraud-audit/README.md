# Credit risk and fraud audit — a project from my finance background

My background is in accounts and finance, so the topic of loan defaults interested me. I wanted to understand how a bank checks risk, and when simple accuracy can mislead you.

The data is fully synthetic: 30,000 loans that I created myself. It is not real bank data, and I have not worked in a bank. This is only a learning project. It cannot be used to decide whether anyone should get a loan.

## My biggest lesson: accuracy can lie

At first, I was happy to see high accuracy. Then I understood the problem. In this data, 87.89% of loans are good, so even a useless rule that says "nobody will default" would look 87.89% accurate. The useful threshold (0.20) was only 80.7% accurate, but it caught more of the real defaults.

The model caught 88.9% of defaults, but it also flagged 2,466 good customers by mistake. There is always this trade-off, and it should be stated clearly.

## What the data showed

The overall default rate was 12.1%. It was much higher for customers with a credit score below 580, at 30.6%, and for loans with a DTI above 40%, at 23.9%.

I also made a simple fraud check using rules such as a sudden large transaction, rapid transactions and an unusual location. This is a rules-based check, not a full fraud model.

## What I learnt

In risk work, one accuracy number is not enough. You also need to ask how many real defaults were caught, and how many good customers were stopped by mistake.
