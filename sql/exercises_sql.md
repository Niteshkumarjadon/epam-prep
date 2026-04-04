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

Check `solutions/sql_reference.sql` when you are done.
