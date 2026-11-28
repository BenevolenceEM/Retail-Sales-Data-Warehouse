SELECT c.country, SUM(f.quantity) AS qty_sold
FROM fact_sales f
JOIN dim_country c
ON f.countrykey = cid. countrykey
GROUP BY c.country
ORDER BY qty_sold DESC;