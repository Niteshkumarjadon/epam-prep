#!/usr/bin/env python3
"""Solution for ex02."""
from __future__ import annotations

import sqlite3
from pathlib import Path

SQL_DIR = Path(__file__).resolve().parent.parent / "sql"


def load_into_memory() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    conn.executescript((SQL_DIR / "schema.sql").read_text())
    conn.executescript((SQL_DIR / "seed.sql").read_text())
    conn.commit()
    return conn


def avg_salary_by_designation(conn: sqlite3.Connection) -> list[tuple[str, float]]:
    cur = conn.execute(
        """
        SELECT designation, ROUND(AVG(salary), 2)
        FROM salary_sheet
        GROUP BY designation
        ORDER BY designation
        """
    )
    return [(str(d), float(a)) for d, a in cur.fetchall()]


if __name__ == "__main__":
    conn = load_into_memory()
    try:
        print(avg_salary_by_designation(conn))
    finally:
        conn.close()
