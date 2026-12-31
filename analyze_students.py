"""Explore the included illustrative student performance dataset."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

DATA = Path(__file__).parent / "data" / "student_scores.csv"
OUTPUT = Path(__file__).parent / "outputs"
OUTPUT.mkdir(exist_ok=True)

def main():
    df = pd.read_csv(DATA)
    print("\nDATA PREVIEW")
    print(df.head())
    print("\nSUMMARY")
    print(df.describe(numeric_only=True).round(2))
    print("\nCORRELATION WITH EXAM SCORE")
    print(df.select_dtypes("number").corr()["exam_score"].sort_values(ascending=False).round(2))
    df.groupby(pd.cut(df["study_hours_per_week"], bins=[0,5,10,15,25]))["exam_score"].mean().plot(
        kind="bar", title="Average Exam Score by Weekly Study Hours", ylabel="Average exam score")
    plt.tight_layout()
    plt.savefig(OUTPUT / "study_hours_vs_exam_score.png", dpi=160)
    print(f"\nChart saved to {OUTPUT / 'study_hours_vs_exam_score.png'}")

if __name__ == "__main__":
    main()
