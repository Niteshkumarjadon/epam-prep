# SQL exercises (do these in order)

Use the venv, then open `sql_lab.py` patterns or run `sqlite3 interview_lab.db` after `python sql_lab.py`.

## Warm-up (matches typical screeners)

1. **Average salary by designation** from `salary_sheet` only.
2. **List each person’s name** with their **latest** salary row (hint: `MAX(effective_year)` or window `ROW_NUMBER`).

## Intermediate (EPAM-style depth)

3. For each **designation**, find employees whose salary is **strictly above** that designation’s average (self-join or subquery vs window — try both mentally).
4. **Window:** `AVG(salary) OVER (PARTITION BY designation)` — explain in an interview why this differs from `GROUP BY`.

## Advanced (14 YOE narrative: “I design robust pipelines”)

5. **Duplicate / versioning:** Some `id` values appear twice (two years). Write a query that returns **one row per employee** with **designation and salary from the most recent year only**, then compute average salary by designation on that deduplicated set.
6. **NULL safety:** If you `LEFT JOIN` a third table that is missing some IDs, how does `AVG` behave? (Be ready to say: SQLite ignores NULL numerators in AVG; know `COUNT(*)` vs `COUNT(salary)`.)

## Joins & anti-joins

7. **`LEFT JOIN`:** List **names** of people in `employee_directory` who have **no** matching row in `salary_sheet` (hint: `WHERE s.id IS NULL` after left joining payroll).

8. **`NOT EXISTS`:** Solve exercise 7 again using `NOT EXISTS` instead of `LEFT JOIN`.

## `HAVING` & conditional logic

9. Which **designations** appear in `salary_sheet` for **two or more distinct employees** (`COUNT(DISTINCT id)`)? Use `HAVING`.

10. **Latest row + `CASE`:** From **only the most recent `effective_year` per `id`**, label each row `Low` / `Mid` / `High` where Low = under 70k, Mid = 70k–90k inclusive, High = above 90k.

## Windows beyond `ROW_NUMBER`

11. **`LAG`:** For each row in `salary_sheet`, show `id`, `effective_year`, `salary`, and the **previous** salary for that same `id` (null on the first year). Order by employee and year.

12. **Row-level vs group average:** On **every** `salary_sheet` row, show `id`, `designation`, `salary`, and that row’s designation average using `AVG(salary) OVER (PARTITION BY designation)` — no `GROUP BY` in the outer query.

## How to actually master this

Follow **`SQL_MASTERY_PATH.md`** (phases + weekly drill). Re-do exercises **from memory** until they feel easy; then add LeetCode/StrataScratch DB problems.

Check `solutions/sql_reference.sql` when you are done.
