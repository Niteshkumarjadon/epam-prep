#!/usr/bin/env python3
"""
Optional — Pandas is common in data-heavy EPAM roles. Same marks problem, vectorized.

Run only after: pip install -r requirements.txt (venv active)
"""
from __future__ import annotations

import pandas as pd

ROWS = [
    {"student_id": "S1", "subject": "Math", "marks": 80},
    {"student_id": "S1", "subject": "Physics", "marks": 70},
    {"student_id": "S1", "subject": "Chemistry", "marks": 90},
    {"student_id": "S2", "subject": "Math", "marks": 60},
    {"student_id": "S2", "subject": "Physics", "marks": 65},
    {"student_id": "S2", "subject": "Chemistry", "marks": 72},
    {"student_id": "S3", "subject": "Math", "marks": 95},
    {"student_id": "S3", "subject": "Physics", "marks": 88},
]

df = pd.DataFrame(ROWS)

# Interview one-liners to explain:
print("Mean per subject:\n", df.groupby("subject")["marks"].mean())
print("Mean per student:\n", df.groupby("student_id")["marks"].mean())
print("Overall mean:", df["marks"].mean())
