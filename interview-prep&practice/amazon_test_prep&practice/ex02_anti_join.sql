-- ============================================================
-- Exercise 02: Anti-join (rows in one table with NO match in another)
--
-- Problem:
--   Return the customers who have never placed an order.
--   Output columns: customer_id, customer_name
--   Order by customer_id.
-- ============================================================

-- ===== SETUP =====
DROP SCHEMA IF EXISTS ex02 CASCADE;
CREATE SCHEMA ex02;
SET search_path TO ex02;

CREATE TABLE customers (
  customer_id   INT PRIMARY KEY,
  customer_name TEXT
);

CREATE TABLE orders (
  order_id    INT PRIMARY KEY,
  customer_id INT,
  order_date  DATE
);

INSERT INTO customers VALUES
(1, 'Anna'),
(2, 'Ben'),
(3, 'Chloe'),
(4, 'David'),
(5, 'Emma');

INSERT INTO orders VALUES
(10, 1, '2025-01-03'),
(11, 1, '2025-02-10'),
(12, 3, '2025-02-11'),
(13, 5, '2025-03-01'),
(14, NULL, '2025-03-02');  -- an order with a missing customer (a NULL trap!)

-- ===== SOLUTION =====
-- NOT EXISTS keeps a customer only if the subquery finds no order for them.
-- It is the safest anti-join: it works correctly even when orders.customer_id
-- contains NULLs.
SELECT c.customer_id, c.customer_name
FROM customers c
WHERE NOT EXISTS (
  SELECT 1
  FROM orders o
  WHERE o.customer_id = c.customer_id
)
ORDER BY c.customer_id;

-- Another correct way: LEFT JOIN, then keep rows where the join found nothing.
--   SELECT c.customer_id, c.customer_name
--   FROM customers c
--   LEFT JOIN orders o ON o.customer_id = c.customer_id
--   WHERE o.order_id IS NULL
--   ORDER BY c.customer_id;
--
-- Trap: NOT IN returns NO rows here, because orders.customer_id has a NULL.
--   WHERE c.customer_id NOT IN (SELECT customer_id FROM orders)  -- returns nothing!
-- "x NOT IN (1, 3, NULL)" is never TRUE, so avoid NOT IN on nullable columns.

-- ===== EXPECTED =====
-- 2|Ben
-- 4|David
