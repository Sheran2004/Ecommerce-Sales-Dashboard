-- ============================================================
-- E-COMMERCE SALES ANALYSIS - SQL QUERIES
-- Tables: orders, customers, returns
-- ============================================================

-- 1. TOTAL SALES, PROFIT, ORDERS OVERVIEW
SELECT
    COUNT(DISTINCT Order_ID)      AS Total_Orders,
    SUM(Revenue)                  AS Total_Revenue,
    SUM(Profit)                   AS Total_Profit,
    ROUND(SUM(Profit)*100.0/SUM(Revenue), 2) AS Overall_Profit_Margin_Pct
FROM orders
WHERE Order_Status = 'Delivered';


-- 2. MONTHLY SALES TREND
SELECT
    strftime('%Y-%m', Order_Date) AS Order_Month,
    SUM(Revenue)  AS Monthly_Revenue,
    SUM(Profit)   AS Monthly_Profit,
    COUNT(Order_ID) AS Orders_Count
FROM orders
WHERE Order_Status = 'Delivered'
GROUP BY Order_Month
ORDER BY Order_Month;


-- 3. REGIONAL PERFORMANCE
SELECT
    Region,
    COUNT(Order_ID)        AS Total_Orders,
    SUM(Revenue)           AS Total_Revenue,
    SUM(Profit)            AS Total_Profit,
    ROUND(AVG(Revenue),2)  AS Avg_Order_Value
FROM orders
WHERE Order_Status = 'Delivered'
GROUP BY Region
ORDER BY Total_Revenue DESC;


-- 4. TOP 10 PRODUCTS BY REVENUE
SELECT
    Sub_Category,
    SUM(Quantity)  AS Units_Sold,
    SUM(Revenue)   AS Total_Revenue,
    SUM(Profit)    AS Total_Profit
FROM orders
WHERE Order_Status = 'Delivered'
GROUP BY Sub_Category
ORDER BY Total_Revenue DESC
LIMIT 10;


-- 5. CATEGORY-WISE PROFIT MARGIN
SELECT
    Category,
    SUM(Revenue) AS Revenue,
    SUM(Profit)  AS Profit,
    ROUND(SUM(Profit)*100.0/SUM(Revenue), 2) AS Profit_Margin_Pct
FROM orders
WHERE Order_Status = 'Delivered'
GROUP BY Category
ORDER BY Profit_Margin_Pct DESC;


-- 6. CUSTOMER SEGMENTATION - REVENUE CONTRIBUTION
SELECT
    Customer_Segment,
    COUNT(DISTINCT Customer_ID) AS Unique_Customers,
    COUNT(Order_ID)             AS Total_Orders,
    SUM(Revenue)                AS Total_Revenue,
    ROUND(AVG(Revenue),2)       AS Avg_Order_Value
FROM orders
WHERE Order_Status = 'Delivered'
GROUP BY Customer_Segment
ORDER BY Total_Revenue DESC;


-- 7. TOP 10 CUSTOMERS BY SPEND
SELECT
    o.Customer_ID,
    c.Customer_Name,
    c.Segment,
    COUNT(o.Order_ID) AS Total_Orders,
    SUM(o.Revenue)    AS Total_Spent
FROM orders o
JOIN customers c ON o.Customer_ID = c.Customer_ID
WHERE o.Order_Status = 'Delivered'
GROUP BY o.Customer_ID, c.Customer_Name, c.Segment
ORDER BY Total_Spent DESC
LIMIT 10;


-- 8. PAYMENT METHOD ANALYSIS
SELECT
    Payment_Method,
    COUNT(Order_ID)  AS Order_Count,
    SUM(Revenue)     AS Total_Revenue,
    ROUND(COUNT(Order_ID)*100.0/(SELECT COUNT(*) FROM orders), 2) AS Pct_of_Orders
FROM orders
GROUP BY Payment_Method
ORDER BY Order_Count DESC;


-- 9. ORDER STATUS BREAKDOWN (Returns/Cancellations Impact)
SELECT
    Order_Status,
    COUNT(Order_ID) AS Order_Count,
    SUM(Revenue)    AS Revenue_Impact,
    ROUND(COUNT(Order_ID)*100.0/(SELECT COUNT(*) FROM orders), 2) AS Pct_of_Total
FROM orders
GROUP BY Order_Status
ORDER BY Order_Count DESC;


-- 10. RETURN REASON ANALYSIS
SELECT
    Return_Reason,
    COUNT(*) AS Return_Count,
    SUM(Refund_Amount) AS Total_Refund_Amount
FROM returns
GROUP BY Return_Reason
ORDER BY Return_Count DESC;


-- 11. STATE-WISE TOP PERFORMERS
SELECT
    State,
    Region,
    SUM(Revenue) AS Total_Revenue,
    SUM(Profit)  AS Total_Profit,
    COUNT(Order_ID) AS Total_Orders
FROM orders
WHERE Order_Status = 'Delivered'
GROUP BY State, Region
ORDER BY Total_Revenue DESC
LIMIT 10;


-- 12. AGE GROUP vs SPENDING PATTERN
SELECT
    c.Age_Group,
    COUNT(o.Order_ID) AS Total_Orders,
    SUM(o.Revenue)    AS Total_Revenue,
    ROUND(AVG(o.Revenue),2) AS Avg_Order_Value
FROM orders o
JOIN customers c ON o.Customer_ID = c.Customer_ID
WHERE o.Order_Status = 'Delivered'
GROUP BY c.Age_Group
ORDER BY Total_Revenue DESC;


-- 13. SHIPPING TYPE vs DELIVERY PERFORMANCE
SELECT
    Shipping_Type,
    COUNT(Order_ID) AS Total_Orders,
    ROUND(AVG(julianday(Ship_Date) - julianday(Order_Date)), 2) AS Avg_Processing_Days,
    SUM(Revenue) AS Total_Revenue
FROM orders
GROUP BY Shipping_Type;


-- 14. DISCOUNT IMPACT ON PROFIT
SELECT
    Discount_Pct,
    COUNT(Order_ID) AS Orders,
    SUM(Revenue)    AS Revenue,
    SUM(Profit)     AS Profit,
    ROUND(SUM(Profit)*100.0/SUM(Revenue), 2) AS Profit_Margin_Pct
FROM orders
WHERE Order_Status = 'Delivered'
GROUP BY Discount_Pct
ORDER BY Discount_Pct;


-- 15. YEAR-OVER-YEAR GROWTH
SELECT
    strftime('%Y', Order_Date) AS Year,
    SUM(Revenue) AS Total_Revenue,
    SUM(Profit)  AS Total_Profit,
    COUNT(Order_ID) AS Total_Orders
FROM orders
WHERE Order_Status = 'Delivered'
GROUP BY Year
ORDER BY Year;
