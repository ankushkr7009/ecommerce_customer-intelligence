DESCRIBE retail_sales;

SELECT COUNT(*) AS total_records FROM retail_sales;

SELECT * FROM retail_sales LIMIT 10;

SELECT
	COUNT(*) AS total_records,
    SUM(CustomerID IS NULL) AS missing_customers,
    SUM(Description IS NULL) AS missing_descriptions
FROM retail_sales;

SELECT 
	SUM(Revenue) AS total_revenue,
    MIN(Revenue) AS minimum_revenue,
    MAX(Revenue) AS maximum_revenue
FROM retail_sales;

SELECT 
	COUNT(*) AS total_records,
    SUM(UnitPrice <= 0) AS negative_quantity,
    SUM(Is_Cancelled = 1 ) AS cancelled_records,
    SUM(Is_Return = 1) AS return_records,
    SUM(Revenue) AS total_revenue
FROM retail_sales;

