#!/usr/bin/env python3
"""
Interactive Q&A (terminal). Run with venv:
  source .venv/bin/activate
  python interactive_quiz.py

Type your answer; get hints and the model answer after each question.
"""
from __future__ import annotations

import random
import textwrap


def wrap(s: str) -> str:
    return textwrap.fill(s.strip(), width=88)


class Question:
    def __init__(
        self,
        prompt: str,
        hints: list[str],
        model_answer: str,
        tags: str = "",
    ) -> None:
        self.prompt = prompt
        self.hints = hints
        self.model_answer = model_answer
        self.tags = tags


QUESTIONS: list[Question] = [
    Question(
        prompt=(
            "You have two tables: salary_sheet(id, designation, salary) and "
            "employee_directory(id, name). In words, how do you get average salary per designation "
            "and include the person name only when listing rows (not for the aggregate)?"
        ),
        hints=[
            "GROUP BY applies to which table for AVG(salary) by designation?",
            "JOIN comes before or after aggregation depending on whether you need names per row.",
        ],
        model_answer=(
            "For the aggregate: SELECT designation, AVG(salary) FROM salary_sheet GROUP BY designation. "
            "Names are not needed for that average. If you need one row per employee with name and salary, "
            "JOIN employee_directory ON id first, then aggregate or filter; if multiple salary rows per id, "
            "dedupe to latest year before joining or averaging."
        ),
        tags="SQL",
    ),
    Question(
        prompt=(
            "What is the difference between GROUP BY and PARTITION BY in SQL windows? "
            "Give one sentence each."
        ),
        hints=[
            "GROUP BY collapses rows; OVER() keeps row grain.",
        ],
        model_answer=(
            "GROUP BY collapses rows into one row per group. PARTITION BY in a window function keeps every row "
            "and computes a value (e.g. AVG) over a slice of rows defined by the partition, without collapsing."
        ),
        tags="SQL",
    ),
    Question(
        prompt=(
            "In Python you have a list of dicts: student_id, subject, marks. "
            "How would you compute average marks per student without pandas?"
        ),
        hints=[
            "collections.defaultdict(list) or a dict of lists.",
            "Average = sum / count for each student_id.",
        ],
        model_answer=(
            "Iterate rows, bucket marks by student_id in a dict of lists (or defaultdict(list)), "
            "then for each student compute sum(marks)/len(marks). Optionally use a second pass for per-subject."
        ),
        tags="Python",
    ),
    Question(
        prompt=(
            "RPA to AI: name one reliability practice from RPA that still applies when calling an LLM in a pipeline."
        ),
        hints=[
            "Think logging, retries, golden files, human review.",
        ],
        model_answer=(
            "Examples: validate outputs against rules or a golden test set; log inputs/outputs for audit; "
            "retry with backoff on API failures; escalate or route low-confidence results to human review — "
            "same operational discipline as bot exception queues."
        ),
        tags="Behavioral",
    ),
    Question(
        prompt=(
            "SQLite: does AVG(column) include NULL values in the numerator? What about COUNT(*) vs COUNT(column)?"
        ),
        hints=[
            "NULLs are ignored in AVG of that column.",
        ],
        model_answer=(
            "AVG ignores NULLs in that column (does not treat NULL as 0). COUNT(*) counts all rows; "
            "COUNT(column) counts non-NULL values in that column."
        ),
        tags="SQL",
    ),
    Question(
        prompt=(
            "How do you list rows from table A that have **no** match in table B using two different patterns?"
        ),
        hints=[
            "LEFT JOIN B ON ... WHERE B.key IS NULL",
            "WHERE NOT EXISTS (SELECT 1 FROM B WHERE B.key = A.key)",
        ],
        model_answer=(
            "Common patterns: (1) LEFT JOIN B ON A.key = B.key WHERE B.key IS NULL; "
            "(2) SELECT FROM A WHERE NOT EXISTS (SELECT 1 FROM B WHERE B.key = A.key). "
            "Both express an anti-join; EXISTS is often clear when the match condition is complex."
        ),
        tags="SQL",
    ),
    Question(
        prompt=(
            "When do you use HAVING instead of WHERE with aggregates?"
        ),
        hints=[
            "WHERE filters rows before grouping; HAVING filters groups after GROUP BY.",
        ],
        model_answer=(
            "WHERE applies before aggregation (filters raw rows). HAVING applies after GROUP BY "
            "to filter groups (e.g. HAVING COUNT(*) > 1). You cannot reference aggregate results in WHERE."
        ),
        tags="SQL",
    ),
]


def run_session(shuffle: bool = True, tags_filter: str | None = None) -> None:
    qs = list(QUESTIONS)
    if tags_filter:
        tf = tags_filter.strip().lower()
        qs = [q for q in qs if q.tags.lower() == tf]
        if not qs:
            print(f"No questions with tags={tags_filter!r}. Available: {sorted({q.tags for q in QUESTIONS})}")
            return
    if shuffle:
        random.shuffle(qs)

    print(wrap("EPAM prep — interactive quiz. Type a one-line answer, then see the model answer."))
    print("Commands: hint | skip | quit\n")

    for i, q in enumerate(qs, 1):
        print(f"\n{'='*60}\n[{q.tags}] Question {i}/{len(qs)}\n{'='*60}")
        print(wrap(q.prompt))

        while True:
            try:
                line = input("> ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\nBye.")
                return
            low = line.lower()
            if low in ("quit", "exit", "q"):
                print("Bye.")
                return
            if low == "hint":
                for h in q.hints:
                    print("Hint:", wrap(h))
                continue
            break

        if line.lower() != "skip":
            print("\n(Compare your answer with the model below.)\n")
        print("Model answer:\n", wrap(q.model_answer), "\n")

        cont = input("Press Enter for next question (or q to quit): ").strip().lower()
        if cont == "q":
            print("Bye.")
            return


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser(description="Interactive EPAM prep quiz")
    p.add_argument("--no-shuffle", action="store_true", help="Fixed order")
    p.add_argument(
        "--tags",
        metavar="TAG",
        help="Only questions with this tag (e.g. SQL, Python, Behavioral)",
    )
    args = p.parse_args()
    run_session(shuffle=not args.no_shuffle, tags_filter=args.tags)
