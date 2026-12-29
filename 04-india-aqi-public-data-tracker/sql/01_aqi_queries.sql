SELECT city, ROUND(AVG(aqi),1) avg_aqi, MAX(aqi) max_aqi,
  SUM(CASE WHEN aqi>200 THEN 1 ELSE 0 END) poor_or_worse_days
FROM aqi_daily WHERE quality_flag='ok' GROUP BY city ORDER BY avg_aqi DESC;
SELECT date, city, aqi, AVG(aqi) OVER (PARTITION BY city ORDER BY date ROWS 13 PRECEDING) aqi_14d_avg
FROM aqi_daily ORDER BY city, date;
