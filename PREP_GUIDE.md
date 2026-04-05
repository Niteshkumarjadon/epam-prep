# EPAM interview prep — Python, SQL, RPA → AI story

Use a **virtual environment for every session**:

```bash
cd epam-prep
bash setup_venv.sh
source .venv/bin/activate
```

## How this maps to your background

| RPA / UiPath habit | AI / engineering interview angle |
|-------------------|-----------------------------------|
| Transactional bots, queues, retries | Idempotent pipelines, error handling in code |
| Excel / CSV as source of truth | Normalize in Python/SQL, then load stores or call APIs |
| Rule-based selectors | Data validation, schemas, tests on outputs |
| Orchestrator schedules | Same discipline for batch LLM jobs + monitoring |

**One-liner for Monday:** “I spent years making deterministic automation reliable; I’m applying that to data quality and evaluation as I add Python, SQL, and AI-assisted workflows.”

## Reference docs

- **`PYTHON_INTERVIEW_PRIMER.md`** — Python basics for interviews, pandas, LLM/ETL-style libraries.
- **`RPA_AI_TRANSFORMATION.md`** — how LLMs relate to classic RPA, with your insurance packet example framing.

## Folder map

- `python/ex01_*` — averages from lists (three subjects; handles missing rows).
- `python/ex02_*` — same “avg salary by designation” as SQL, but `sqlite3` from Python.
- `python/ex03_pandas_optional.py` — same problems with `groupby` (common in data roles).
- `sql/` — SQLite schema + `sql_lab.py` + `exercises_sql.md` + solutions. For a structured curriculum, see **`sql/SQL_MASTERY_PATH.md`**.

## Interactive mode (recommended)

1. **`notebooks/interactive_prep.ipynb`** — Jupyter notebook: write code in cells, run **Self-check** cells for instant `assert` feedback. Install extras with `pip install -r requirements.txt`, then from `epam-prep` run `jupyter notebook notebooks/interactive_prep.ipynb`, or open the `.ipynb` in Cursor/VS Code and select the `.venv` interpreter.

2. **`interactive_quiz.py`** — terminal Q&A: type answers; commands `hint`, `skip`, `quit`. Run: `python interactive_quiz.py`

## Study order (before Monday)

1. Work through **`notebooks/interactive_prep.ipynb`** (or implement `ex01_marks_starter.py` without peeking at solutions).
2. Run `python sql/sql_lab.py`, then work through `sql/exercises_sql.md`.
3. Implement `ex02_sqlite_from_python_starter.py` (or finish Part 2 in the notebook).
4. Read `sql/solutions/sql_reference.sql` and explain each query out loud.
5. Optional: run `python python/ex03_pandas_optional.py` and be able to say what `groupby` does.

## Verbal patterns that sound senior

- **SQL:** “I’d confirm grain — one row per employee per year or one current row — before averaging.”
- **Python:** “I’d use a defaultdict to accumulate marks, then compute means so missing subjects don’t zero out averages incorrectly.”
- **LLM / automation:** “Same as RPA: logging, golden test cases, and human review for high-risk fields.”

## Using an LLM

See `python/ex04_llm_prompt_template.txt` for tutor-style prompts (quiz, edge cases, not live cheating).
