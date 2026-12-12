"""
Module 04 – Student Performance Data Analysis and REST API Integration
Run: python src/analyze_student_performance.py
"""
from pathlib import Path
import json
import requests
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "student_performance.csv"
REPORT_DIR = ROOT / "reports"
REPORT_DIR.mkdir(exist_ok=True)

def load_and_clean_data(path: Path) -> pd.DataFrame:
    data = pd.read_csv(path)
    data = data.drop_duplicates()
    numeric_cols = data.select_dtypes(include=np.number).columns
    for col in numeric_cols:
        data[col] = data[col].fillna(data[col].median())
    return data

def fetch_api_data() -> list:
    url = "https://jsonplaceholder.typicode.com/posts"
    response = requests.get(url, timeout=20)
    response.raise_for_status()
    payload = response.json()
    if not isinstance(payload, list):
        raise ValueError("Expected a JSON array from the API")
    return payload

def main():
    sns.set_theme()
    data = load_and_clean_data(DATA_PATH)
    data["result"] = np.where(data["exam_score"] >= 50, "Pass", "Needs Improvement")

    print("\\nDATA PREVIEW")
    print(data.head().to_string(index=False))
    print("\\nSUMMARY")
    print(data[["attendance_pct", "study_hours_per_day", "assignment_score", "exam_score"]].describe().round(2))
    print("\\nAVERAGE EXAM SCORE BY DEPARTMENT")
    print(data.groupby("department")["exam_score"].mean().round(2))

    plt.figure(figsize=(8, 5))
    sns.histplot(data["exam_score"], bins=10, kde=True)
    plt.title("Distribution of Exam Scores")
    plt.xlabel("Exam score")
    plt.tight_layout()
    plt.savefig(REPORT_DIR / "exam_score_distribution.png", dpi=150)
    plt.close()

    plt.figure(figsize=(8, 5))
    sns.barplot(data=data, x="department", y="exam_score", errorbar=None)
    plt.title("Average Exam Score by Department")
    plt.ylabel("Average exam score")
    plt.tight_layout()
    plt.savefig(REPORT_DIR / "department_average_scores.png", dpi=150)
    plt.close()

    posts = fetch_api_data()
    print("\\nAPI STATUS: success")
    print("Number of posts received:", len(posts))
    print("First API record:", json.dumps(posts[0], indent=2))

    report = [
        "# Student Performance Analysis – Generated Summary",
        f"- Records after duplicate removal: {len(data)}",
        f"- Overall average exam score: {data['exam_score'].mean():.2f}",
        f"- Overall average attendance: {data['attendance_pct'].mean():.2f}%",
        f"- Pass rate (exam score >= 50): {(data['exam_score'] >= 50).mean()*100:.1f}%",
        f"- API records retrieved: {len(posts)}",
        "",
        "Charts: `exam_score_distribution.png` and `department_average_scores.png`."
    ]
    (REPORT_DIR / "Generated_Summary.md").write_text("\\n".join(report), encoding="utf-8")
    print("\\nAnalysis complete. Check the reports/ folder.")

if __name__ == "__main__":
    main()
