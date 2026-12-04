SELECT p.description, SUM(f.revenue) AS total_revenue
FROM fact_sales f
JOIN dim_product p
ON f.productkey = p.productkey
GROUP BY p.description
ORDER BY total_revenue DESC;