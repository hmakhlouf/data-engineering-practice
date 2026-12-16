-- ============================================================
-- Exercise 01: Top-N per group (window function DENSE_RANK)
-- Topic: "find the top 2 ... in each ..." is one of the most common
-- Amazon SQL questions.
--
-- Problem:
--   For each product category, return the 2 products with the
--   highest total revenue (revenue = quantity * unit_price).
--   If two products tie, keep both (so a category can return 3 rows).
--   Output columns: category, product_name, revenue, rnk
--   Order by category, then rnk, then product_name.
-- ============================================================

-- ===== SETUP =====
-- Each exercise lives in its own schema, so table names never clash.
DROP SCHEMA IF EXISTS ex01 CASCADE;
CREATE SCHEMA ex01;
SET search_path TO ex01;

CREATE TABLE products (
  product_id   INT PRIMARY KEY,
  product_name TEXT,
  category     TEXT
);

CREATE TABLE sales (
  sale_id    INT PRIMARY KEY,
  product_id INT REFERENCES products(product_id),
  quantity   INT,
  unit_price NUMERIC(10,2)
);

INSERT INTO products VALUES
(1, 'Kindle',      'Electronics'),
(2, 'Echo Dot',    'Electronics'),
(3, 'Fire TV',     'Electronics'),
(4, 'Headphones',  'Electronics'),
(5, 'SQL Guide',   'Books'),
(6, 'Spark Guide', 'Books'),
(7, 'Python Book', 'Books');

INSERT INTO sales VALUES
(1, 1, 2, 100.00),   -- Kindle      200
(2, 1, 1, 100.00),   -- Kindle      100  -> Kindle total 300
(3, 2, 5,  40.00),   -- Echo Dot    200
(4, 3, 4,  50.00),   -- Fire TV     200  -> ties with Echo Dot
(5, 4, 1,  80.00),   -- Headphones   80
(6, 5, 3,  30.00),   -- SQL Guide    90
(7, 6, 1,  45.00),   -- Spark Guide  45
(8, 7, 2,  25.00);   -- Python Book  50

-- ===== SOLUTION =====
-- Step 1 (CTE): total revenue per product.
-- Step 2: rank products inside each category with DENSE_RANK.
--         PARTITION BY category = "restart the ranking for each category".
--         DENSE_RANK gives ties the same rank and does not skip numbers
--         (300 -> 1, 200 -> 2, 200 -> 2, 80 -> 3).
-- Step 3: keep ranks 1 and 2. We filter in an outer query because a
--         window function cannot be used directly in WHERE.
WITH product_revenue AS (
  SELECT p.category,
         p.product_name,
         SUM(s.quantity * s.unit_price) AS revenue
  FROM products p
  JOIN sales s ON s.product_id = p.product_id
  GROUP BY p.category, p.product_name
),
ranked AS (
  SELECT category,
         product_name,
         revenue,
         DENSE_RANK() OVER (PARTITION BY category ORDER BY revenue DESC) AS rnk
  FROM product_revenue
)
SELECT category, product_name, revenue, rnk
FROM ranked
WHERE rnk <= 2
ORDER BY category, rnk, product_name;

-- ===== EXPECTED =====
-- Books|SQL Guide|90.00|1
-- Books|Python Book|50.00|2
-- Electronics|Kindle|300.00|1
-- Electronics|Echo Dot|200.00|2
-- Electronics|Fire TV|200.00|2

-- Interview tip: say out loud which ranking function you pick and why.
--   ROW_NUMBER -> always 1,2,3 (ties broken randomly, never keeps both)
--   RANK       -> 1,2,2,4 (skips a number after a tie)
--   DENSE_RANK -> 1,2,2,3 (no gaps)
