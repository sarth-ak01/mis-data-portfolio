SELECT CASE WHEN credit_score<600 THEN '<600' WHEN credit_score<650 THEN '600-649'
  WHEN credit_score<700 THEN '650-699' WHEN credit_score<750 THEN '700-749' ELSE '750+' END band,
  COUNT(*) loans, ROUND(100.0*AVG(defaulted),2) default_pct
FROM loans GROUP BY 1 ORDER BY 1;
SELECT employment, COUNT(*) loans, ROUND(100.0*AVG(defaulted),2) default_pct
FROM loans GROUP BY 1;
SELECT COUNT(*) flagged FROM loans WHERE risk_score>=0.20;
