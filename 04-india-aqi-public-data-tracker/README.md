# India AQI tracker

I live in Delhi. In winter we check AQI almost daily. I wanted to see if I can make a simple tracker myself and understand the data properly, not just see one number on phone.

Important: right now the data in this folder is a synthetic demo feed which I made in the same format. It is **not live CPCB data**. I kept the structure API-ready so later I can connect CPCB / data.gov.in / OpenAQ. I do not want to show fake data as real, so I am writing this in starting only.

## What is inside

10 cities, 365 days, 3,650 records. PM2.5, PM10, NO2, AQI category, quality flags.

Delhi average AQI came 214 in my demo year, with 215 days Poor or worse. Winter months were worst, which matches what we see in real life also.

## My learnings

- AQI average can hide bad days, so exceedance days count is also needed
- Missing monitor data is a big issue. If a station is off, average looks better wrongly
- Source and method should be written clearly, otherwise dashboard looks nice but nobody can trust it

## TODO, main pending work

- [ ] Connect real CPCB/data.gov.in API
- [ ] Station-wise data, not only city average
- [ ] Daily auto-refresh

Tools: Python for cleaning, SQL for city queries, Excel + HTML for dashboard.
