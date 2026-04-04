#!/usr/bin/env python3
"""
Exercise 2 — Same salary/designation problem, but from Python (common in automation jobs).

Recreate "average salary by designation" using sqlite3 in memory — no ORM.

Learning point: RPA often ended at "file on disk"; AI-era pipelines expect you to
validate and aggregate in code before calling APIs or loading Snowflake.
"""
from __future__ import annotations

import sqlite3
from pathlib import Path

SQL_DIR = Path(__file__).resolve().parent.parent / "sql"


def load_into_memory() -> sqlite3.Connection:
    """Create in-memory DB, apply schema + seed from ../sql/*.sql, return connection."""
    raise NotImplementedError


def avg_salary_by_designation(conn: sqlite3.Connection) -> list[tuple[str, float]]:
    """Return list of (designation, avg_salary)."""
    raise NotImplementedError


if __name__ == "__main__":
    conn = load_into_memory()
    try:
        print(avg_salary_by_designation(conn))
    finally:
        conn.close()
