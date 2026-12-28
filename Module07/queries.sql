-- One hour of scheduled departures per row. Missing delays are unknown.
SELECT hour, COUNT(*) AS scheduled, COUNT(late) AS observed,
       COUNT(*)-COUNT(late) AS unknown, SUM(late) AS delayed,
       ROUND(100.0*SUM(late)/NULLIF(COUNT(late),0),1) AS pct
FROM departure
WHERE origin=? AND month=?
GROUP BY hour HAVING COUNT(late)>=?
ORDER BY delayed DESC,pct DESC,hour ASC;
