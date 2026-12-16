-- ============================================================
-- Exercise 03: GROUP BY with HAVING
--
-- Problem:
--   Find the customers who placed at least 3 orders in 2025
--   AND spent more than 200 in total in 2025.
--   Output columns: customer_id, order_count, total_spent
--   Order by total_spent descending.
-- ============================================================

-- ===== SETUP =====
DROP SCHEMA IF EXISTS ex03 CASCADE;
CREATE SCHEMA ex03;
SET search_path TO ex03;

CREATE TABLE orders (
  order_id    INT PRIMARY KEY,
  customer_id INT,
  order_date  DATE,
  amount      NUMERIC(10,2)
);

INSERT INTO orders VALUES
(1, 101, '2025-01-05',  50.00),
(2, 101, '2025-02-07', 120.00),
(3, 101, '2025-03-01',  60.00),   -- 101: 3 orders, 230 -> qualifies
(4, 102, '2025-01-10', 300.00),
(5, 102, '2025-01-11', 200.00),   -- 102: only 2 orders -> no
(6, 103, '2025-04-01',  20.00),
(7, 103, '2025-05-01',  30.00),
(8, 103, '2025-06-01',  40.00),   -- 103: 3 orders but only 90 -> no
(9, 104, '2024-12-30', 500.00),   -- 104: this one is 2024, does not count
(10, 104, '2025-01-02', 100.00),
(11, 104, '2025-01-03', 100.00),
(12, 104, '2025-01-04', 100.00),  -- 104: 3 orders in 2025, 300 -> qualifies
(13, 105, '2025-07-01', 150.00),
(14, 105, '2025-07-02', 150.00),
(15, 105, '2025-07-03',  10.00),
(16, 105, '2025-07-04',  10.00);  -- 105: 4 orders, 320 -> qualifies

-- ===== SOLUTION =====
-- WHERE  filters ROWS before grouping (keep only 2025 orders).
-- HAVING filters GROUPS after grouping (uses COUNT / SUM results).
-- Using a date range (>= and <) instead of EXTRACT(YEAR ...) is a good habit:
-- it can use an index on order_date.
SELECT customer_id,
       COUNT(*)    AS order_count,
       SUM(amount) AS total_spent
FROM orders
WHERE order_date >= DATE '2025-01-01'
  AND order_date <  DATE '2026-01-01'
GROUP BY customer_id
HAVING COUNT(*) >= 3
   AND SUM(amount) > 200
ORDER BY total_spent DESC;

-- ===== EXPECTED =====
-- 105|4|320.00
-- 104|3|300.00
-- 101|3|230.00
