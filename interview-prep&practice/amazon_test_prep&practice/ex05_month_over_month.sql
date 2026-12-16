-- ============================================================
-- Exercise 05: Month-over-month growth (DATE_TRUNC + LAG)
--
-- Problem:
--   Show total revenue per month and the growth in percent compared with
--   the previous month, rounded to 1 decimal place.
--   growth_pct = (this_month - last_month) / last_month * 100
--   The first month has no previous month, so its growth_pct is NULL.
--   Output columns: month (as a DATE, first day of the month), revenue, growth_pct
--   Order by month.
-- ============================================================

-- ===== SETUP =====
DROP SCHEMA IF EXISTS ex05 CASCADE;
CREATE SCHEMA ex05;
SET search_path TO ex05;

CREATE TABLE orders (
  order_id   INT PRIMARY KEY,
  order_date DATE,
  amount     NUMERIC(10,2)
);

INSERT INTO orders VALUES
(1, '2025-01-05', 100.00),
(2, '2025-01-20', 100.00),   -- Jan: 200
(3, '2025-02-03', 150.00),
(4, '2025-02-28', 100.00),   -- Feb: 250 -> +25.0 %
(5, '2025-03-15', 200.00),   -- Mar: 200 -> -20.0 %
(6, '2025-04-01', 120.00),
(7, '2025-04-30', 180.00);   -- Apr: 300 -> +50.0 %

-- ===== SOLUTION =====
-- DATE_TRUNC('month', date) turns 2025-02-28 into 2025-02-01 00:00:00,
-- so all days of a month fall into the same group. ::DATE drops the time.
-- LAG(revenue) brings last month's revenue onto this month's row.
-- Multiply by 100.0 (not 100) to avoid integer division in other databases.
WITH monthly AS (
  SELECT DATE_TRUNC('month', order_date)::DATE AS month,
         SUM(amount) AS revenue
  FROM orders
  GROUP BY 1                     -- "1" = the first column in the SELECT list
)
SELECT month,
       revenue,
       ROUND((revenue - LAG(revenue) OVER (ORDER BY month)) * 100.0
             / LAG(revenue) OVER (ORDER BY month), 1) AS growth_pct
FROM monthly
ORDER BY month;

-- ===== EXPECTED =====
-- 2025-01-01|200.00|
-- 2025-02-01|250.00|25.0
-- 2025-03-01|200.00|-20.0
-- 2025-04-01|300.00|50.0

-- Tip: if last month's revenue could be 0, wrap it with NULLIF(..., 0)
-- to avoid a "division by zero" error.
