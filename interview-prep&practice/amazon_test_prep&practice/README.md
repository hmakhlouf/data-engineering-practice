# Amazon SQL Assessment Prep

SQL practice for the Amazon data engineering interview and online assessment.

## Topics to cover
- Joins (inner, left, self joins, anti joins)
- Aggregations with `GROUP BY` and `HAVING`
- Window functions (`ROW_NUMBER`, `RANK`, `DENSE_RANK`, `LAG`, `LEAD`, running totals)
- CTEs and subqueries
- Dates (month-over-month, rolling windows, retention)
- Top-N per group, duplicates, gaps and islands

## How each exercise is written
1. The problem and the tables it uses, at the top of the file.
2. The solution, with a comment on every important step.
3. Sample data and the expected output, so it can be run and checked.

## Exercises
| File | Topic |
|------|-------|
| `ex01_top_n_per_group.sql` | Top-N per group with `DENSE_RANK` (ties) |
| `ex02_anti_join.sql` | Customers with no orders (`NOT EXISTS`, `LEFT JOIN ... IS NULL`, the `NOT IN` + NULL trap) |
| `ex03_group_by_having.sql` | `WHERE` vs `HAVING`, date ranges |
| `ex04_running_total_and_lag.sql` | Running total with `SUM() OVER`, day-to-day change with `LAG` |
| `ex05_month_over_month.sql` | Month-over-month growth % with `DATE_TRUNC` and `LAG` |
| `ex06_gaps_and_islands.sql` | Longest streak of consecutive days |
| `ex07_remove_duplicates.sql` | Keep the latest row per key with `ROW_NUMBER` |

Each file has three parts:
- `-- ===== SETUP =====` creates its own schema (`ex01`, `ex02`, ...) with tables and sample data. It is safe to re-run.
- `-- ===== SOLUTION =====` the model answer, with comments on each step.
- `-- ===== EXPECTED =====` the rows the answer must return (columns separated by `|`, an empty column means NULL).

## How to practise
1. In DBeaver, open an exercise file and run **only the SETUP part** (select it, then Alt+X).
2. Read the problem at the top and write your own query first, without looking at the solution.
3. Save your query to a file (for example `my_answer.sql`) and check it:
   ```bash
   python check_answers.py ex03 my_answer.sql
   ```
4. Compare with the model solution and its comments.

Order matters, like HackerRank's hidden tests, so always finish with `ORDER BY`.

## Checking all model solutions
```bash
cd "interview-prep&practice/amazon_test_prep&practice"
python check_answers.py          # all exercises
python check_answers.py ex05     # one exercise
```
The checker uses the `psql` program and only the Python standard library. It connects with the usual PostgreSQL settings, for example `PGDATABASE=postgres python check_answers.py`.
If `psql` is not on your PATH (Homebrew installs `postgresql@17` without linking it), point to it:
```bash
PSQL=/usr/local/opt/postgresql@17/bin/psql python check_answers.py
```
