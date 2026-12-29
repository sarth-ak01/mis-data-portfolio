# Delhi winter, in numbers: my AQI tracker

> I live in Delhi. In winter we check AQI almost daily. I wanted to see if I can make a simple tracker myself and understand the data properly, not just see one number on phone.

## First, an honesty note

Right now the data in this folder is a **synthetic demo feed** which I made in the same format. It is **not live CPCB data**. I kept the structure API-ready so later I can connect CPCB / data.gov.in / OpenAQ. I do not want to show fake data as real, so I am writing this at the start only.

## Coverage

**10 cities x 365 days = 3,650 records** — PM2.5, PM10, NO2, AQI category and quality flags.

## The Delhi picture

- Average AQI in my demo year: **214**
- Days Poor or worse: **215**
- Winter months were the worst, which matches what we see in real life also.

## Three things this taught me

1. An AQI average can hide bad days, so an exceedance-days count is also needed.
2. Missing monitor data is a big issue — if a station is off, the average looks better wrongly.
3. Source and method should be written clearly, otherwise the dashboard looks nice but nobody can trust it.

## Main pending work

- [ ] Connect real CPCB/data.gov.in API
- [ ] Station-wise data, not only city average
- [ ] Daily auto-refresh

_Tools: Python for cleaning, SQL for city queries, Excel + HTML for the dashboard._
