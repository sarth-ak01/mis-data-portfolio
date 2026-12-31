# India AQI tracker — I live in Delhi, and the air made me build this

I live in Delhi. In winter, we check the AQI every day, but one number on a phone does not tell the full story. Was this month worse than last winter? How many days were actually bad? Is Noida better than Delhi?

That is why I made this project: a simple report card for 10 cities that anyone can read in two minutes.

**One thing first:** the data in this folder is a synthetic demo that I created myself in the same format as real data. It is not live CPCB data, and these numbers should not be treated as the actual air quality of any city. I have kept the structure ready so that I can connect real data from CPCB or data.gov.in later.

## What the demo year showed

10 cities × 365 days = 3,650 records. In the demo, Delhi's average was 242 and it had 112 severe days. Lucknow was the second worst, at 214. Bengaluru was the best, at 71.

Winter was clearly the worst: December averaged 311 and January 295, while the monsoon was much cleaner, at 88.

## What I did

I wrote SQL to flag severe days, compared cities, and made a winter trend chart in Python. The workbook is in Excel.

## What is still left

The next step is to connect real CPCB or data.gov.in data. Until then, this stays clearly labelled as a synthetic demo.
