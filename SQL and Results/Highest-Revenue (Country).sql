SELECT c.country, SUM(f.revenue) AS total_revenue
FROM fact_sales f
JOIN dim_country c
ON f.countrykey = c.countrykey
GROUP BY c.country
ORDER BY total_revenue DESC;