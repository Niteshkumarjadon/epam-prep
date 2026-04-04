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
