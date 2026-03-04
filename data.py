import pandas as pd

def get_topics():
    return pd.DataFrame([
        {"topic": "Algebra",       "pct": 38},
        {"topic": "Trigonometry",  "pct": 42},
        {"topic": "Calculus",      "pct": 45},
        {"topic": "Probability",   "pct": 52},
        {"topic": "Geometry",      "pct": 57},
        {"topic": "Functions",     "pct": 64},
        {"topic": "Sequences",     "pct": 67},
        {"topic": "Statistics",    "pct": 72},
        {"topic": "Number Theory", "pct": 78},
    ])

def get_students():
    return pd.DataFrame([
        {"name": "Chan Sopheap",   "scores": [45, 50, 40, 60, 55, 70, 65, 80, 75]},
        {"name": "Lim Dara",       "scores": [70, 60, 65, 75, 80, 85, 78, 90, 88]},
        {"name": "Noun Vicheka",   "scores": [30, 35, 40, 45, 50, 55, 60, 65, 70]},
        {"name": "Sok Pisey",      "scores": [80, 75, 70, 85, 78, 90, 88, 95, 92]},
        {"name": "Heng Ratana",    "scores": [40, 45, 50, 55, 45, 60, 58, 65, 70]},
        {"name": "Mao Bunthoeun",  "scores": [60, 55, 65, 70, 72, 68, 75, 80, 77]},
    ])

def get_items():
    return pd.DataFrame([
        {"item":  1, "topic": "Algebra",       "answer": "A", "pct": 38},
        {"item":  2, "topic": "Algebra",       "answer": "C", "pct": 42},
        {"item":  3, "topic": "Trigonometry",  "answer": "B", "pct": 40},
        {"item":  4, "topic": "Trigonometry",  "answer": "D", "pct": 44},
        {"item":  5, "topic": "Calculus",      "answer": "A", "pct": 45},
        {"item":  6, "topic": "Calculus",      "answer": "B", "pct": 48},
        {"item":  7, "topic": "Probability",   "answer": "C", "pct": 52},
        {"item":  8, "topic": "Probability",   "answer": "A", "pct": 55},
        {"item":  9, "topic": "Geometry",      "answer": "D", "pct": 57},
        {"item": 10, "topic": "Geometry",      "answer": "B", "pct": 58},
        {"item": 11, "topic": "Functions",     "answer": "A", "pct": 64},
        {"item": 12, "topic": "Functions",     "answer": "C", "pct": 66},
        {"item": 13, "topic": "Sequences",     "answer": "B", "pct": 67},
        {"item": 14, "topic": "Sequences",     "answer": "D", "pct": 70},
        {"item": 15, "topic": "Statistics",    "answer": "A", "pct": 72},
        {"item": 16, "topic": "Statistics",    "answer": "C", "pct": 74},
        {"item": 17, "topic": "Number Theory", "answer": "B", "pct": 78},
        {"item": 18, "topic": "Number Theory", "answer": "A", "pct": 80},
        {"item": 19, "topic": "Calculus",      "answer": "C", "pct": 46},
        {"item": 20, "topic": "Probability",   "answer": "D", "pct": 53},
    ])

def get_exam_history():
    return pd.DataFrame([
        {"Exam": "Mock Exam #3 — Mathematics", "Date": "Jun 10, 2025", "Students": 32, "Avg Score (%)": 63.4, "Weak Topics": 5, "Status": "✅ Complete"},
        {"Exam": "Mock Exam #2 — Mathematics", "Date": "Apr 22, 2025", "Students": 30, "Avg Score (%)": 59.2, "Weak Topics": 7, "Status": "✅ Complete"},
        {"Exam": "Mock Exam #1 — Mathematics", "Date": "Feb 14, 2025", "Students": 31, "Avg Score (%)": 51.8, "Weak Topics": 9, "Status": "✅ Complete"},
    ])
