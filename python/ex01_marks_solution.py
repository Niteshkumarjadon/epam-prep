#!/usr/bin/env python3
"""Solution for ex01 — compare after your attempt."""
from __future__ import annotations

from collections import defaultdict

ROWS: list[dict[str, str | int]] = [
    {"student_id": "S1", "subject": "Math", "marks": 80},
    {"student_id": "S1", "subject": "Physics", "marks": 70},
    {"student_id": "S1", "subject": "Chemistry", "marks": 90},
    {"student_id": "S2", "subject": "Math", "marks": 60},
    {"student_id": "S2", "subject": "Physics", "marks": 65},
    {"student_id": "S2", "subject": "Chemistry", "marks": 72},
    {"student_id": "S3", "subject": "Math", "marks": 95},
    {"student_id": "S3", "subject": "Physics", "marks": 88},
]


def average_marks_per_subject(rows: list[dict[str, str | int]]) -> dict[str, float]:
    by_subject: dict[str, list[int]] = defaultdict(list)
    for r in rows:
        by_subject[str(r["subject"])].append(int(r["marks"]))
    return {s: sum(vals) / len(vals) for s, vals in by_subject.items()}


def average_marks_per_student(rows: list[dict[str, str | int]]) -> dict[str, float]:
    by_student: dict[str, list[int]] = defaultdict(list)
    for r in rows:
        by_student[str(r["student_id"])].append(int(r["marks"]))
    return {sid: sum(vals) / len(vals) for sid, vals in by_student.items()}


def overall_class_average(rows: list[dict[str, str | int]]) -> float:
    vals = [int(r["marks"]) for r in rows]
    return sum(vals) / len(vals)


if __name__ == "__main__":
    print("Per subject:", average_marks_per_subject(ROWS))
    print("Per student:", average_marks_per_student(ROWS))
    print("Overall:", overall_class_average(ROWS))
