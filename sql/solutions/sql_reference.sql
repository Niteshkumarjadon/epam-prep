-- Reference solutions — try without peeking first.

-- 1) Average salary by designation
SELECT designation, ROUND(AVG(salary), 2) AS avg_salary
FROM salary_sheet
GROUP BY designation;

-- 2) Latest salary per employee with name
WITH ranked AS (
  SELECT
    s.id,
    s.designation,
    s.salary,
    s.effective_year,
    ROW_NUMBER() OVER (PARTITION BY s.id ORDER BY s.effective_year DESC) AS rn
  FROM salary_sheet s
)
SELECT d.name, r.designation, r.salary, r.effective_year
FROM ranked r
JOIN employee_directory d ON d.id = r.id
WHERE r.rn = 1
ORDER BY d.name;

-- 3) Above designation average (correlated subquery style)
SELECT s.id, s.designation, s.salary,
       (SELECT AVG(s2.salary) FROM salary_sheet s2 WHERE s2.designation = s.designation) AS desig_avg
FROM salary_sheet s
WHERE s.salary > (
  SELECT AVG(s3.salary) FROM salary_sheet s3 WHERE s3.designation = s.designation
);

-- 5) Dedupe to latest year per id, then avg by designation
WITH latest AS (
  SELECT id, designation, salary, effective_year,
         ROW_NUMBER() OVER (PARTITION BY id ORDER BY effective_year DESC) AS rn
  FROM salary_sheet
)
SELECT designation, ROUND(AVG(salary), 2)
FROM latest
WHERE rn = 1
GROUP BY designation;

-- ---------------------------------------------------------------------------
-- Interview extras: moving average, cumulative sum, UNBOUNDED PRECEDING
-- (SQLite 3.25+. Paste into `sqlite3 interview_lab.db` or any engine.)
-- Credit-style grain: one row per customer per day of spend.
-- ---------------------------------------------------------------------------
-- SQLite: VALUES rows expose column1, column2, column3 (not AS t(a,b,c) like Postgres).
WITH daily_spend AS (
  SELECT
    column1 AS customer_id,
    column2 AS day_seq,
    column3 AS spend_amount
  FROM (VALUES
    (101, 1, 100.0),
    (101, 2,  50.0),
    (101, 3, 200.0),
    (101, 4,  80.0),
    (102, 1,  30.0),
    (102, 2,  40.0),
    (102, 3,  35.0)
  )
)
SELECT
  customer_id,
  day_seq,
  spend_amount,
  -- Running total from first day in partition up to this row (cumulative sum)
  SUM(spend_amount) OVER (
    PARTITION BY customer_id
    ORDER BY day_seq
    ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
  ) AS cum_spend,
  -- 3-day trailing average including current row (need 3 prior rows including current)
  AVG(spend_amount) OVER (
    PARTITION BY customer_id
    ORDER BY day_seq
    ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
  ) AS moving_avg_3d
FROM daily_spend
ORDER BY customer_id, day_seq;

-- Phrases for interview:
-- "UNBOUNDED PRECEDING" = start of the partition (all prior rows in order).
-- "2 PRECEDING AND CURRENT ROW" = current row plus two before = window of up to 3 rows.
-- Moving average on sparse calendar data often uses RANGE or different keys — I'd align
-- the window to business days or impute zeros if the product needs it.

-- 7) Directory rows with no payroll (LEFT JOIN anti-pattern)
SELECT d.id, d.name
FROM employee_directory d
LEFT JOIN salary_sheet s ON s.id = d.id
WHERE s.id IS NULL;

-- 8) Same as 7 with NOT EXISTS
SELECT d.id, d.name
FROM employee_directory d
WHERE NOT EXISTS (
  SELECT 1 FROM salary_sheet s WHERE s.id = d.id
);

-- 9) Designations with >= 2 distinct employees in salary_sheet
SELECT designation
FROM salary_sheet
GROUP BY designation
HAVING COUNT(DISTINCT id) >= 2;

-- 10) Latest year per id, then salary band
WITH latest AS (
  SELECT id, designation, salary, effective_year,
         ROW_NUMBER() OVER (PARTITION BY id ORDER BY effective_year DESC) AS rn
  FROM salary_sheet
)
SELECT id, designation, salary,
  CASE
    WHEN salary < 70000 THEN 'Low'
    WHEN salary <= 90000 THEN 'Mid'
    ELSE 'High'
  END AS band
FROM latest
WHERE rn = 1;

-- 11) Previous salary per employee (year-over-year)
SELECT id, effective_year, salary,
  LAG(salary) OVER (PARTITION BY id ORDER BY effective_year) AS prev_salary
FROM salary_sheet
ORDER BY id, effective_year;

-- 12) Designation average on every row (window, no collapse)
SELECT id, designation, salary, effective_year,
  ROUND(AVG(salary) OVER (PARTITION BY designation), 2) AS desig_avg_on_row
FROM salary_sheet
ORDER BY designation, id, effective_year;
