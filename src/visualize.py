"""
Bonus Module: Visualizations using Matplotlib
"""

import matplotlib
matplotlib.use("Agg")  # non-interactive backend, safe for saving files
import matplotlib.pyplot as plt
import pandas as pd


def create_visualizations(df: pd.DataFrame, out_dir: str) -> None:
    print("\n" + "=" * 60)
    print("BONUS MODULE: VISUALIZATIONS")
    print("=" * 60)

    # 1. Marks distribution histogram
    plt.figure(figsize=(8, 5))
    plt.hist(df["Marks"], bins=20, color="#4C72B0", edgecolor="black")
    plt.title("Distribution of Marks")
    plt.xlabel("Marks")
    plt.ylabel("Number of Students")
    plt.tight_layout()
    plt.savefig(f"{out_dir}/marks_distribution.png")
    plt.close()

    # 2. Grade distribution bar chart
    plt.figure(figsize=(8, 5))
    grade_counts = df["Grade"].value_counts().sort_index()
    plt.bar(grade_counts.index, grade_counts.values, color="#55A868", edgecolor="black")
    plt.title("Grade Distribution")
    plt.xlabel("Grade")
    plt.ylabel("Number of Students")
    plt.tight_layout()
    plt.savefig(f"{out_dir}/grade_distribution.png")
    plt.close()

    # 3. Study Hours vs Marks scatter plot
    plt.figure(figsize=(8, 5))
    plt.scatter(df["StudyHours"], df["Marks"], alpha=0.5, color="#C44E52")
    plt.title("Study Hours vs Marks")
    plt.xlabel("Study Hours")
    plt.ylabel("Marks")
    plt.tight_layout()
    plt.savefig(f"{out_dir}/study_hours_vs_marks.png")
    plt.close()

    # 4. Attendance vs Marks scatter plot
    plt.figure(figsize=(8, 5))
    plt.scatter(df["Attendance"], df["Marks"], alpha=0.5, color="#8172B2")
    plt.title("Attendance vs Marks")
    plt.xlabel("Attendance (%)")
    plt.ylabel("Marks")
    plt.tight_layout()
    plt.savefig(f"{out_dir}/attendance_vs_marks.png")
    plt.close()

    print(f"\nSaved 4 charts to: {out_dir}")
    print(" - marks_distribution.png")
    print(" - grade_distribution.png")
    print(" - study_hours_vs_marks.png")
    print(" - attendance_vs_marks.png")
