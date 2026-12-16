-- ============================================================
-- Exercise 07: Duplicates (keep only the latest row per key with ROW_NUMBER)
--
-- Problem:
--   The customer_addresses table received the same customer several times
--   (every address change adds a new row). Return only the LATEST address
--   of each customer (highest updated_at).
--   Output columns: customer_id, city, updated_at
--   Order by customer_id.
-- ============================================================

-- ===== SETUP =====
DROP SCHEMA IF EXISTS ex07 CASCADE;
CREATE SCHEMA ex07;
SET search_path TO ex07;

CREATE TABLE customer_addresses (
  customer_id INT,
  city        TEXT,
  updated_at  TIMESTAMP
);

INSERT INTO customer_addresses VALUES
(1, 'Berlin',  '2025-01-01 10:00'),
(1, 'Munich',  '2025-03-15 09:30'),   -- latest for customer 1
(2, 'Hamburg', '2025-02-01 12:00'),   -- only row for customer 2
(3, 'Cologne', '2025-01-10 08:00'),
(3, 'Cologne', '2025-01-10 08:00'),   -- exact duplicate row
(3, 'Bonn',    '2025-04-01 18:45');   -- latest for customer 3

-- ===== SOLUTION =====
-- ROW_NUMBER numbers each customer's rows from newest (1) to oldest.
-- Unlike RANK, it never gives two rows the same number, so "rn = 1"
-- always keeps exactly one row per customer, even for exact duplicates.
WITH numbered AS (
  SELECT customer_id,
         city,
         updated_at,
         ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY updated_at DESC) AS rn
  FROM customer_addresses
)
SELECT customer_id, city, updated_at
FROM numbered
WHERE rn = 1
ORDER BY customer_id;

-- ===== EXPECTED =====
-- 1|Munich|2025-03-15 09:30:00
-- 2|Hamburg|2025-02-01 12:00:00
-- 3|Bonn|2025-04-01 18:45:00

-- Related question: "find the duplicated rows" ->
--   SELECT customer_id, city, updated_at, COUNT(*)
--   FROM customer_addresses
--   GROUP BY customer_id, city, updated_at
--   HAVING COUNT(*) > 1;
