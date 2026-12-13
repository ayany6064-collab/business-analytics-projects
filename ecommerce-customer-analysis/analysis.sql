USE SCHEMA ECOMMERCE.PUBLIC;

-- 1. Clean the data
CREATE OR REPLACE TABLE sales AS
SELECT invoice, customer_id, country,
       invoicedate AS order_date,
       quantity * price AS revenue
FROM raw_sales
WHERE customer_id IS NOT NULL
  AND invoice NOT LIKE 'C%' AND quantity > 0 AND price > 0;

-- 2. RFM scores
CREATE OR REPLACE VIEW rfm AS
WITH base AS (
  SELECT customer_id,
         DATEDIFF(day, MAX(order_date), (SELECT MAX(order_date) FROM sales)) AS recency,
         COUNT(DISTINCT invoice) AS frequency,
         SUM(revenue) AS monetary
  FROM sales
  GROUP BY customer_id
)
SELECT base.*,
       NTILE(5) OVER (ORDER BY recency DESC) AS r,
       NTILE(5) OVER (ORDER BY frequency) AS f,
       NTILE(5) OVER (ORDER BY monetary) AS m
FROM base;

-- 3. Customer segments
SELECT CASE WHEN r >= 4 AND f >= 4 THEN 'Champions'
            WHEN r <= 2 AND f >= 4 THEN 'At Risk'
            WHEN r >= 4 AND f <= 2 THEN 'New/Recent'
            WHEN r <= 2 AND f <= 2 THEN 'Lost'
            ELSE 'Regular' END AS segment,
       COUNT(*) AS customers,
       ROUND(AVG(monetary), 2) AS avg_clv,
       ROUND(AVG(IFF(recency > 90, 1, 0)) * 100, 1) AS churn_pct
FROM rfm
GROUP BY segment;

-- 4. Days between orders (LAG)
WITH o AS (
  SELECT customer_id, invoice, MIN(order_date) AS d
  FROM sales
  GROUP BY customer_id, invoice
)
SELECT customer_id, d,
       DATEDIFF(day, LAG(d) OVER (PARTITION BY customer_id ORDER BY d), d) AS gap_days
FROM o;

-- 5. Customer rank in each country (DENSE_RANK)
SELECT country, customer_id, SUM(revenue) AS total,
       DENSE_RANK() OVER (PARTITION BY country ORDER BY SUM(revenue) DESC) AS rnk
FROM sales
GROUP BY country, customer_id;