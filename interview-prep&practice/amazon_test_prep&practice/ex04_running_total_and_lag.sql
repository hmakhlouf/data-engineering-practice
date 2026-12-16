-- ============================================================
-- Exercise 04: Running total and previous-row comparison (SUM OVER, LAG)
--
-- Problem:
--   For each seller and each day, show:
--     - daily_sales     : total sales of that day
--     - running_total   : sales from the seller's first day up to this day
--     - change_vs_prev  : daily_sales minus the seller's previous day's sales
--                         (NULL on the seller's first day)
--   Output columns: seller_id, sale_date, daily_sales, running_total, change_vs_prev
--   Order by seller_id, sale_date.
-- ============================================================

-- ===== SETUP =====
DROP SCHEMA IF EXISTS ex04 CASCADE;
CREATE SCHEMA ex04;
SET search_path TO ex04;

CREATE TABLE sales (
  sale_id   INT PRIMARY KEY,
  seller_id INT,
  sale_date DATE,
  amount    NUMERIC(10,2)
);

INSERT INTO sales VALUES
(1, 1, '2025-03-01', 100.00),
(2, 1, '2025-03-01',  50.00),   -- seller 1 sells twice on 03-01 -> 150
(3, 1, '2025-03-02',  80.00),
(4, 1, '2025-03-04', 200.00),
(5, 2, '2025-03-01',  30.00),
(6, 2, '2025-03-03',  60.00),
(7, 2, '2025-03-03',  10.00);   -- seller 2 on 03-03 -> 70

-- ===== SOLUTION =====
-- Step 1: one row per seller per day (GROUP BY), because the raw table can
--         have several sales on the same day.
-- Step 2: window functions on top of the daily rows.
--   SUM(...) OVER (PARTITION BY seller ORDER BY date) -> running total.
--     With ORDER BY, the default window is "from the first row up to this row".
--   LAG(daily_sales) -> the value from the previous row of the same seller.
WITH daily AS (
  SELECT seller_id,
         sale_date,
         SUM(amount) AS daily_sales
  FROM sales
  GROUP BY seller_id, sale_date
)
SELECT seller_id,
       sale_date,
       daily_sales,
       SUM(daily_sales) OVER (PARTITION BY seller_id ORDER BY sale_date) AS running_total,
       daily_sales - LAG(daily_sales) OVER (PARTITION BY seller_id ORDER BY sale_date) AS change_vs_prev
FROM daily
ORDER BY seller_id, sale_date;

-- ===== EXPECTED =====
-- 1|2025-03-01|150.00|150.00|
-- 1|2025-03-02|80.00|230.00|-70.00
-- 1|2025-03-04|200.00|430.00|120.00
-- 2|2025-03-01|30.00|30.00|
-- 2|2025-03-03|70.00|100.00|40.00

-- Note: LAG looks at the previous ROW, not the previous calendar day.
-- Seller 1 has no sales on 03-03, so 03-04 is compared with 03-02.
