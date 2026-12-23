# Day 1 — Advanced Python for AI I

**Status:** Started 23 Dec 2026. Not complete until code + 5 answers are reviewed.

## Concept in one line
AI engineering code fails less when data shapes are explicit: typed functions, dataclasses for records, pathlib for files, generators for large data.

## Example
```python
from dataclasses import dataclass
from pathlib import Path

@dataclass
class Student:
    name: str
    marks: float
    attendance: float

def risk_label(s: Student) -> str:
    if s.marks < 40 or s.attendance < 60:
        return "high"
    if s.marks < 60 or s.attendance < 75:
        return "medium"
    return "low"

print(risk_label(Student("Yug", 72, 82)))
```

## Today's exercise
Build `exercises/day01_student_analytics.py`:
1. `Student` dataclass: name, marks, attendance, subject.
2. `validate_student()` raising `ValueError` for marks/attendance outside 0–100.
3. `group_summary(students)` returning per-subject count, average marks, high-risk count.
4. Read records from a list of dicts; skip/report invalid rows without crashing.
5. Print a clean summary. No pandas today — pure Python.

## 5 assessment questions
1. Why use a dataclass instead of a dict for a student record?
2. What does `-> str` do, and what does it not do at runtime?
3. When is a generator better than returning a list?
4. Why is `pathlib.Path` safer than string paths?
5. Your function receives marks = 140. What should happen, and why not silently clamp it?

## Submit
Code + output + 5 answers + "sabse confusing part ___ tha". Hints before solution.
