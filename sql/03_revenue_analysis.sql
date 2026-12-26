USE ecommerce_db;

SELECT 
	ROUND(SUM(Revenue), 2) AS total_revenue
FROM retail_sales;

SELECT 
	DATE_FORMAT(InvoiceDate, '%Y-%m') AS month,
    ROUND(SUM(Revenue), 2) AS monthly_revenue
FROM retail_sales
GROUP BY DATE_FORMAT(InvoiceDate, '%Y-%m')
ORDER BY month;

SELECT
	Description,
    ROUND(SUM(Revenue), 2) AS total_revenue
FROM retail_sales
GROUP BY Description
ORDER BY total_revenue DESC
LIMIT 10;

SELECT 
	Country,
    ROUND(SUM(Revenue), 2) AS total_revenue
FROM retail_sales
GROUP BY Country
ORDER BY total_revenue DESC;

SELECT
	CustomerID,
    ROUND(SUM(Revenue), 2) AS total_spent
FROM retail_sales
WHERE CustomerID IS NOT NULL
GROUP BY CustomerID
ORDER BY total_spent desc
LIMIT 10;