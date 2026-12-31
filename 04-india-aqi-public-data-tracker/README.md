# India AQI Tracker

I live in Delhi, and in winter everyone checks the AQI. But one number on a
phone does not answer the questions people actually ask: was this month worse
than last winter? How many days were genuinely bad? Is Noida's air any better
than Delhi's?

So I built a simple report card for 10 cities that a non-technical reader can
understand in two minutes — a ranked bar chart coloured on the Indian AQI
scale, the winter trend beside it, and the count of bad days next to every
average.

![India AQI dashboard](charts/dashboard.png)

> **Honesty note, read first:** the data in this folder is a **synthetic demo
> feed** that I generated in a realistic, API-ready format (the `source`
> column of `data/aqi_daily.csv` says so on every row). It is **not live CPCB
> data**, and none of these numbers should be quoted as a real city's actual
> air quality. The structure is built so a real CPCB / data.gov.in feed can
> replace the demo file without changing the dashboard.

## What the demo year shows

10 cities × 365 days = 3,650 city-days (2025-01-01 to 2025-12-31). Every
figure below was recomputed from `data/aqi_daily.csv` by
`python/dashboard_aqi.py`; nothing is typed in by hand.

- **Delhi is worst** — average AQI 214 (Poor band), with 215 of 365 days
  Poor or worse (AQI > 200). Only 7 days in the whole year were Satisfactory
  or better, and not one day was Good.
- **Noida is close behind** — average 190, 166 Poor-or-worse days. In this
  demo data, moving from Delhi to Noida does not fix the air; the problem is
  regional.
- **Chennai (78) and Bengaluru (83) are cleanest**, with 3 and 2
  Poor-or-worse days respectively.
- **Winter is the problem.** Across all 10 cities, January averages 187 and
  July averages 83. The Dec–Feb average (183) is about 2.1× the Jul–Aug
  average (88), so preparation — alerts, masks, school guidance — has to
  start in October, not on the first bad morning.

## The lesson I took from this

An average can mislead. Kolkata averages 151, which reads as "Moderate", yet
73 of its days — one day in five — were Poor or worse. That is why the
dashboard puts the Poor-or-worse day count right beside every city's average
instead of hiding it in a table.

Data quality matters just as much: 74 records (2.0%) carry a `suspect`
quality flag. A real version has to publish coverage and suspect-record
share next to any city grade, otherwise a broken monitor quietly makes a
city look clean.

## How it is built

| File | What it is |
|---|---|
| `data/aqi_daily.csv` | Synthetic demo feed: date, city, AQI, PM2.5, PM10, NO2, humidity, AQI category, source, quality flag |
| `python/dashboard_aqi.py` | Recomputes every number from the CSV and rebuilds the PNG, HTML and Excel dashboard |
| `charts/dashboard.png` | The dashboard image above (Times New Roman headings, Arial body, pale sky/grey background) |
| `dashboard.html` | The same dashboard as a standalone web page |
| `excel/India_AQI_Dashboard.xlsx` | Dashboard sheet with native Excel charts, plus `City_Summary` and `Monthly` sheets where every figure is a live formula over the `Data` sheet |
| `city_report_cards.md` | A report card for each of the 10 cities, with the grading rubric explained |
| `powerbi_dax.md` | DAX measures for rebuilding the same view in Power BI |
| `sql/01_aqi_queries.sql` | SQL versions of the main questions |
| `python/fetch_aqi_api.py` | Starting point for connecting a real API feed |

Definitions used throughout: **Poor-or-worse day** = AQI > 200;
**Satisfactory or better** = AQI ≤ 100. AQI bands follow the Indian scale:
Good 0–50, Satisfactory 51–100, Moderate 101–200, Poor 201–300,
Very Poor 301–400, Severe 401–500. Bar colours are interpolated between
these band colours, green through to maroon.

## Reproduce it

```bash
python python/dashboard_aqi.py
```

This prints the recomputed city table and monthly averages, then rewrites
`charts/dashboard.png`, `dashboard.html` and
`excel/India_AQI_Dashboard.xlsx`.

## Limitations and next step

- The data is synthetic, so the findings demonstrate the *format*, not real
  air quality. No Severe day (AQI > 400) occurs in the demo year; the worst
  single day is Delhi at 373.
- One value per city per day hides station-level differences within a city.
- Next step: get a data.gov.in API key, connect the real CPCB feed through
  `python/fetch_aqi_api.py`, and publish coverage % beside every grade.
