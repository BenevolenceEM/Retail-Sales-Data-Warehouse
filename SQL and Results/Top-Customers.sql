SELECT cid.customerid, SUM(f.revenue) AS cust_spend
FROM fact_sales f
JOIN dim_customer cid
ON f.customerkey = cid.customerkey
GROUP BY cid.customerid
ORDER BY cust_spend DESC;