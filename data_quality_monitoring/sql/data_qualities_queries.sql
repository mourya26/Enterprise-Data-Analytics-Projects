-- ======================================
-- DATA QUALITY CHECKS
-- ======================================


-- 1 Duplicate Transaction IDs

SELECT Transaction_ID, COUNT(*) AS duplicate_count
FROM transactions
GROUP BY Transaction_ID
HAVING COUNT(*) > 1;



-- 2 Missing Payment Types

SELECT *
FROM transactions
WHERE Payment_Type IS NULL
   OR Payment_Type = '';



-- 3 Invalid Transaction Amounts

SELECT *
FROM transactions
WHERE Amount <= 0;



-- 4 Future Transaction Dates

SELECT *
FROM transactions
WHERE Transaction_Date > CURRENT_DATE;



-- 5 Transaction Volume by Region

SELECT
Region,
COUNT(*) AS total_transactions,
SUM(Amount) AS total_revenue
FROM transactions
GROUP BY Region;



-- 6 Payment Method Distribution

SELECT
Payment_Type,
COUNT(*) AS transaction_count
FROM transactions
GROUP BY Payment_Type;



-- 7 Order Status Breakdown

SELECT
Order_Status,
COUNT(*) AS orders
FROM transactions
GROUP BY Order_Status;