#!/usr/bin/env python3
"""
Hands-on SQL lab (SQLite). Use with venv: source ../.venv/bin/activate
Run: python sql_lab.py
"""
from __future__ import annotations

import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DB_PATH = ROOT / "interview_lab.db"


def connect() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def reset_database() -> None:
    if DB_PATH.exists():
        DB_PATH.unlink()
    conn = connect()
    try:
        conn.executescript((ROOT / "schema.sql").read_text())
        conn.executescript((ROOT / "seed.sql").read_text())
        conn.commit()
    finally:
        conn.close()


def run_query(sql: str) -> list[sqlite3.Row]:
    conn = connect()
    try:
        cur = conn.execute(sql)
        return cur.fetchall()
    finally:
        conn.close()


def print_rows(label: str, rows: list[sqlite3.Row]) -> None:
    print(f"\n=== {label} ===")
    if not rows:
        print("(no rows)")
        return
    keys = rows[0].keys()
    print(" | ".join(keys))
    print("-" * 60)
    for r in rows:
        print(" | ".join(str(r[k]) for k in keys))


if __name__ == "__main__":
    reset_database()
    print(f"Database ready at {DB_PATH}")

    # Baseline: average salary per designation (interview classic)
    print_rows(
        "Average salary by designation",
        run_query(
            """
            SELECT designation, ROUND(AVG(salary), 2) AS avg_salary
            FROM salary_sheet
            GROUP BY designation
            ORDER BY designation
            """
        ),
    )

    # Join directory to show names (two-table question)
    print_rows(
        "Salary rows with employee name",
        run_query(
            """
            SELECT d.name, s.designation, s.salary, s.effective_year
            FROM salary_sheet s
            JOIN employee_directory d ON d.id = s.id
            ORDER BY d.name, s.effective_year
            """
        ),
    )
