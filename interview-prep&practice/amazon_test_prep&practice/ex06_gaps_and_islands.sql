-- ============================================================
-- Exercise 06: Gaps and islands (longest streak of consecutive days)
--
-- Problem:
--   Each row is a day a user logged in (a user can log in several times
--   a day). For each user, find their longest streak of consecutive login days.
--   Output columns: user_id, longest_streak
--   Order by user_id.
-- ============================================================

-- ===== SETUP =====
DROP SCHEMA IF EXISTS ex06 CASCADE;
CREATE SCHEMA ex06;
SET search_path TO ex06;

CREATE TABLE logins (
  user_id    INT,
  login_date DATE
);

INSERT INTO logins VALUES
(1, '2025-05-01'), (1, '2025-05-02'), (1, '2025-05-03'),   -- streak of 3
(1, '2025-05-05'), (1, '2025-05-06'),                      -- streak of 2
(2, '2025-05-01'), (2, '2025-05-01'),                      -- same day twice
(2, '2025-05-03'), (2, '2025-05-04'), (2, '2025-05-05'),
(2, '2025-05-06'),                                         -- streak of 4
(3, '2025-05-10');                                         -- streak of 1

-- ===== SOLUTION =====
-- The trick: in a run of consecutive days, the date goes up by 1 and the
-- row number goes up by 1, so (date - row_number) stays the SAME.
-- That constant value works as a "group id" for each streak (island).
--
--   login_date   rn   login_date - rn
--   05-01        1    04-30   <- island A
--   05-02        2    04-30   <- island A
--   05-03        3    04-30   <- island A
--   05-05        4    05-01   <- island B
--   05-06        5    05-01   <- island B
--
-- Step 1: remove duplicate days (DISTINCT), or the trick breaks.
-- Step 2: number each user's days, and compute the group id.
-- Step 3: count the days in each island, then take the max per user.
WITH days AS (
  SELECT DISTINCT user_id, login_date
  FROM logins
),
islands AS (
  SELECT user_id,
         login_date,
         -- In PostgreSQL, DATE - INT gives a DATE
         login_date - ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY login_date)::INT AS grp
  FROM days
),
streaks AS (
  SELECT user_id, grp, COUNT(*) AS streak_length
  FROM islands
  GROUP BY user_id, grp
)
SELECT user_id, MAX(streak_length) AS longest_streak
FROM streaks
GROUP BY user_id
ORDER BY user_id;

-- ===== EXPECTED =====
-- 1|3
-- 2|4
-- 3|1
