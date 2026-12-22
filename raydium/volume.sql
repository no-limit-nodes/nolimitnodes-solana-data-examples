SELECT utc_day, count(*) AS swaps, sum(swap_usd::DECIMAL(20,2)) AS volume_usd
FROM read_csv_auto('swaps.csv')
WHERE pool = 'example-pool'
GROUP BY utc_day
ORDER BY utc_day;
