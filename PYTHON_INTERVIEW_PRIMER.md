# Python basics for interviews (+ pandas, LLM, automation pipelines)

Short reference for coding screens and “explain at a whiteboard” questions. Practice by rewriting examples without looking.

---

## 1. Why Python in interviews

- Readable syntax, strong standard library, huge ecosystem (data, web, automation, ML/LLM).
- Expect: **solve a small problem in code**, **read/debug a snippet**, **explain time/space roughly**, **know when to use which library** (not every API detail).

---

## 2. Core syntax you must be fluent in

### Indentation & blocks

- Indentation defines `if`, `for`, `while`, `def`, `class` bodies (use 4 spaces).

### Variables & types (mental model)

- **Dynamic typing**: names refer to objects; use **type hints** in real code and interviews when you can.
- Common built-ins: `int`, `float`, `str`, `bool`, `None`.

### Collections

- **`list`**: ordered, mutable: `[1, 2]`, append, slice `s[1:3]`.
- **`tuple`**: ordered, immutable: `(1, 2)`.
- **`dict`**: key → value: `{"a": 1}`; `.get("a", default)`.
- **`set`**: unique elements, fast membership: `{1, 2, 3}`.

### Strings

- F-strings: `f"x={x}"`; multiline `"""..."""`.
- `split`, `strip`, `join`, `replace`.

### Control flow

- `if / elif / else`, `for x in iterable`, `while`, `break`, `continue`.
- `for i, v in enumerate(items):`, `for k, v in d.items():`.
- Ternary: `y = a if cond else b`.

### Functions

- `def name(a: int, b: int = 0) -> str:`
- `*args`, `**kwargs` for variable arguments.
- **Pure functions** (no hidden globals) are easier to test—say that in interviews.

### Comprehensions (very common in screens)

- List: `[x * 2 for x in nums if x > 0]`
- Dict: `{k: v for k, v in items}`
- Set: `{x for x in nums}`

### Modules & imports

- `import math`, `from pathlib import Path`.
- `if __name__ == "__main__":` — runs only when script executed directly.

### Errors

- `try / except / finally`, `raise ValueError("...")`.
- Prefer **specific** exceptions; in interviews, mention validating inputs early.

### Files & paths

- **`pathlib.Path`**: `Path("data") / "file.csv"`, `.read_text()`, `.write_text()`.
- **Context manager**: `with open(path) as f: data = f.read()`.

### JSON & CSV (pipelines)

- `import json` → `json.loads(str)`, `json.dumps(obj)`.
- `import csv` → `csv.DictReader(f)` for row dicts.

### OOP (light)

- `class Box: def __init__(self, x): self.x = x`
- **Inheritance** when “is-a”; **composition** (hold another object) often clearer.
- **Dataclasses** (`@dataclass`) for small data carriers—mention if you know them.

### Iterators & generators

- `yield` for lazy sequences (memory-efficient streams)—good one-liner for senior tone.

---

## 3. Standard library often named in “automation / backend” roles

| Module        | Typical use |
|---------------|-------------|
| `pathlib`     | Paths, files |
| `csv`, `json` | Tabular + API payloads |
| `logging`     | Production logs (not `print` everywhere) |
| `datetime`    | Timestamps, parsing |
| `subprocess`  | Calling external tools (careful with shell injection) |
| `threading` / `asyncio` | Concurrency (know conceptually) |
| `unittest` / `pytest` | Tests |

---

## 4. Pandas (data prep — very common)

**What it is:** `DataFrame` (table) and `Series` (column); vectorized ops on columns.

**Core ideas to say in an interview:**

- **Row grain**: one row = one transaction / one employee / one day—always state it before joining or aggregating.
- **Read**: `pd.read_csv("file.csv")`.
- **Filter**: `df[df["col"] > 0]`.
- **Columns**: `df["new"] = df["a"] + df["b"]`.
- **Group + aggregate**: `df.groupby("dept")["salary"].mean()`.
- **Join**: `pd.merge(left, right, on="id", how="left")` — know `inner` vs `left`.
- **Missing data**: `isna()`, `fillna()`, or explicit business rules.
- **Export**: `df.to_csv("out.csv", index=False)`.

**Pitfall to mention:** chained indexing (`df[a][b]`) vs `.loc` / `.iloc`—prefer `.loc` for clarity.

---

## 5. Libraries typical in LLM / “AI automation” pipelines

These are **categories**; exact package names vary by company.

### HTTP & APIs

- **`requests`**: REST calls to LLM gateways, internal services.
- **`httpx`**: sync/async HTTP (common in newer code).

### LLM provider SDKs

- **`openai`**: official client for OpenAI-compatible APIs.
- **Vendor SDKs**: Anthropic, Google, etc.—pattern is the same: **messages in → completion out**.

### Orchestration & agents (high level)

- **`langchain`** / **`langgraph`**: chaining prompts, tools, graphs (very common in job descriptions; know *what problem* they solve, not every class).
- **`llama-index`**: indexing documents + retrieval (RAG).

### Schemas & validation (important for reliable pipelines)

- **`pydantic`**: validate JSON/config/API payloads—reduces runtime surprises.

### Tokenization & local models (if role is ML-adjacent)

- **`transformers`**, **`tokenizers`** (Hugging Face): loading models, token limits.

### Embeddings & vector DBs (concept + names)

- Embeddings: OpenAI / sentence-transformers, etc.
- Stores: **FAISS**, **Chroma**, **pgvector**, **Pinecone**, **Weaviate**—interview answer: “embed text → store vector → similarity search for RAG.”

### Observability & evals

- **LangSmith**, **Weights & Biases**, **Phoenix**, etc.—say you’d **log traces**, **version prompts**, **measure quality** on a golden set.

---

## 6. RPA-style / “pipeline” Python (batch jobs, ETL, bots)

RPA tools (e.g. UiPath) often pair with Python for **data cleanup, API calls, ML**. In Python land the analog is:

| Concern | Typical tools |
|--------|----------------|
| Scheduling | **cron**, **Airflow**, **Prefect**, **Dagster**, simple **schedule** lib |
| Queues / workers | **Celery**, **RQ**, **Kafka** (via `kafka-python` or frameworks) |
| Excel | **openpyxl**, **pandas** (`read_excel`) |
| PDF / docs | **pypdf**, **pdfplumber** (know they exist) |
| Browser automation | **Playwright**, **Selenium** |
| Config | **YAML** (`pyyaml`), **.env** (`python-dotenv`) |
| Secrets | env vars, vaults—never hardcode API keys |

**Interview phrase:** “Same as RPA exception handling: validate outputs, log failures, idempotent retries, dead-letter queue for bad rows.”

---

## 7. How interviewers test you

- **Implement** a function (dict/list problems, SQL-like logic in code).
- **Debug** off-by-one, mutation of shared lists, wrong join key.
- **Explain** complexity roughly: nested loops on *n* → often O(n²); dict lookup → O(1) average.
- **Design** a small pipeline: extract → validate → transform → load → monitor.

---

## 8. Minimal study checklist

- [ ] Write FizzBuzz-style logic without help.
- [ ] Dict counting (`defaultdict` or manual).
- [ ] Read CSV, compute group averages in **pandas** and in **plain Python**.
- [ ] One **`requests`** POST to an API (even mock) + **`pydantic`** model for response.
- [ ] Explain **RAG** in 3 sentences: chunk → embed → retrieve → augment prompt → LLM.

---

## 9. Honest “novice” framing with 14 years experience

- Lead with **reliability, production mindset, stakeholder communication**.
- Say you’re **building Python/SQL depth** for data and AI-assisted automation—not claiming expert ML if you aren’t.

---

*See also: `RPA_AI_TRANSFORMATION.md` for how LLMs relate to classic RPA, and `PREP_GUIDE.md` for exercises.*
