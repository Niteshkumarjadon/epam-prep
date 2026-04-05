# SQL mastery path

Use this as a **loop**: learn a concept → write the query **without** solutions → run it → compare → explain it in one sentence.

**Environment:** from repo root, activate venv, then:

```bash
cd sql
python sql_lab.py
```

Use Python’s SQLite, a GUI (DB Browser for SQLite), or `sqlite3 interview_lab.db`. Re-run `python sql_lab.py` anytime to reset data.

---

## Phase 1 — Relational thinking (days 1–2)

| Skill | What “good” looks like |
|--------|-------------------------|
| **Grain** | You can say “one row = …” before every `JOIN` or `GROUP BY`. |
| **Keys** | You pick the join column and know if it’s 1:1, 1:N, or N:M. |
| **JOIN types** | `INNER`: only matches. `LEFT`: keep left, nulls on right when no match. |

**Practice:** `exercises_sql.md` warm-up items 1–2. Be able to draw the two tables and the join line on paper.

---

## Phase 2 — Aggregation (days 2–4)

| Skill | What “good” looks like |
|--------|-------------------------|
| **`GROUP BY`** | Every non-aggregated selected column appears in `GROUP BY` (or is functionally dependent — know the rule for your engine). |
| **`HAVING`** | Filter **after** grouping (e.g. “designations with at least two people”). |
| **`COUNT(*)` vs `COUNT(col)`** | `*` = rows; `col` = non-null values in that column. |

**Practice:** `exercises_sql.md` items 3, 6, and the new **HAVING** / **anti-join** exercises.

---

## Phase 3 — Subqueries & CTEs (days 4–7)

| Skill | What “good” looks like |
|--------|-------------------------|
| **CTEs (`WITH`)** | Break a problem into named steps: filter → rank → join. Easier to read and test. |
| **Correlated subquery** | Inner query references outer row; know it can be slower on huge data (optimizer may rewrite). |
| **`EXISTS` / `NOT EXISTS`** | Often clearer than `IN` for “is there any matching row?” especially with nulls. |

**Practice:** Re-write the same problem as (a) CTE, (b) inline subquery — same result.

---

## Phase 4 — Window functions (days 7–14)

| Skill | What “good” looks like |
|--------|-------------------------|
| **`PARTITION BY`** | Groups rows for the function **without** collapsing the result set. |
| **`ORDER BY` inside `OVER`** | Defines sequence for `ROW_NUMBER`, running totals, `LAG`/`LEAD`. |
| **Frame** | `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` = cumulative; `N PRECEDING` = moving window. |
| **Ranking** | `ROW_NUMBER` (dense ranks), `RANK` (ties skip), `DENSE_RANK` (ties don’t skip). |

**Practice:** `exercises_sql.md` window + `LAG` exercises; `solutions/sql_reference.sql` credit-style block.

---

## Phase 5 — Interview depth (ongoing)

- **Explain** `GROUP BY` vs `PARTITION BY` in under 20 seconds.
- **Defend** grain: “I’d confirm whether this is current snapshot or history before averaging.”
- **NULLs**: `AVG` ignores nulls; `LEFT JOIN` can create nulls — know how that affects aggregates.
- **Dialect**: SQLite for practice; interviews may use PostgreSQL/BigQuery — window syntax is mostly the same; know `QUALIFY` (Snowflake/BigQuery) exists as sugar over subqueries.

---

## Weekly drill (60–90 minutes)

1. Reset DB: `python sql_lab.py`.
2. Pick **two** exercises from `exercises_sql.md` you have **not** done from memory.
3. Timebox **15 minutes** each; run queries until correct.
4. Open `solutions/sql_reference.sql` only after your attempt.
5. Close the session by **verbalizing** one query as if to an interviewer.

---

## File map

| File | Role |
|------|------|
| `schema.sql` / `seed.sql` | Tables and sample rows |
| `exercises_sql.md` | Problem list (do in order, then repeat) |
| `solutions/sql_reference.sql` | Reference answers + window extras |
| `sql_lab.py` | Reset DB + sample runs |
| `../interactive_quiz.py` | Verbal SQL/Python checks |

---

## If you get stuck

1. Write the **desired output columns** and one example row.  
2. Identify **one** driving table (fact) and **what** you need from others (dimensions).  
3. Add `JOIN` / `WHERE` / `GROUP BY` in that order; only then add windows.  
4. For “dedupe to latest row,” default pattern is `ROW_NUMBER() ... WHERE rn = 1` in a CTE.

Mastery is **repetition with feedback**, not more tutorials. Cycle this path until exercises feel boring — then add a harder dataset (your own CSV → SQLite) or [LeetCode database](https://leetcode.com/problemset/database/) / [StrataScratch](https://www.stratascratch.com/) style problems.
