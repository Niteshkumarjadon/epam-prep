#!/usr/bin/env python3
"""
Exercise 1 — Marks & averages (venv: source ../.venv/bin/activate)

Scenario: RPA used to dump Excel rows; now you normalize in Python before loading a warehouse.

Input shape: list of dicts with keys student_id, subject, marks.
Subjects for this drill: Math, Physics, Chemistry.
"""
from __future__ import annotations

# Sample data — same structure you might get from CSV after UiPath extraction
ROWS: list[dict[str, str | int]] = [
    {"student_id": "S1", "subject": "Math", "marks": 80},
    {"student_id": "S1", "subject": "Physics", "marks": 70},
    {"student_id": "S1", "subject": "Chemistry", "marks": 90},
    {"student_id": "S2", "subject": "Math", "marks": 60},
    {"student_id": "S2", "subject": "Physics", "marks": 65},
    {"student_id": "S2", "subject": "Chemistry", "marks": 72},
    {"student_id": "S3", "subject": "Math", "marks": 95},
    {"student_id": "S3", "subject": "Physics", "marks": 88},
    # S3 missing Chemistry on purpose — your functions should handle partial data fairly
]


def average_marks_per_subject(rows: list[dict[str, str | int]]) -> dict[str, float]:
    """Return mapping subject -> mean marks across students who sat that subject."""
    raise NotImplementedError


def average_marks_per_student(rows: list[dict[str, str | int]]) -> dict[str, float]:
    """Return mapping student_id -> mean of that student's subjects (only subjects present)."""
    raise NotImplementedError


def overall_class_average(rows: list[dict[str, str | int]]) -> float:
    """Single number: mean of all marks rows (each row counts once)."""
    raise NotImplementedError


if __name__ == "__main__":
    print("Per subject:", average_marks_per_subject(ROWS))
    print("Per student:", average_marks_per_student(ROWS))
    print("Overall:", overall_class_average(ROWS))
