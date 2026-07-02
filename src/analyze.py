"""
Module 6: Data Analysis
Module 7: Sorting
Module 8: Grouping
Module 9: Statistical Analysis
"""

import pandas as pd


def analyze_data(df: pd.DataFrame) -> dict:
    """Compute core analysis metrics."""
    print("\n" + "=" * 60)
    print("MODULE 6: DATA ANALYSIS")
    print("=" * 60)

    total_students = len(df)
    passed = (df["Result"] == "Pass").sum()
    failed = (df["Result"] == "Fail").sum()

    results = {
        "average_marks": round(df["Marks"].mean(), 2),
        "highest_marks": df["Marks"].max(),
        "lowest_marks": df["Marks"].min(),
        "average_attendance": round(df["Attendance"].mean(), 2),
        "highest_attendance": df["Attendance"].max(),
        "average_study_hours": round(df["StudyHours"].mean(), 2),
        "pass_percentage": round((passed / total_students) * 100, 2),
        "fail_percentage": round((failed / total_students) * 100, 2),
        "grade_distribution": df["Grade"].value_counts().to_dict(),
    }

    for key, value in results.items():
        print(f"{key.replace('_', ' ').title()}: {value}")

    return results


def sort_data(df: pd.DataFrame) -> None:
    print("\n" + "=" * 60)
    print("MODULE 7: SORTING")
    print("=" * 60)

    print("\n--- Sorted by Marks (Descending) ---")
    print(df.sort_values("Marks", ascending=False)[["Name", "Marks"]].head(10))

    print("\n--- Sorted by Attendance (Descending) ---")
    print(df.sort_values("Attendance", ascending=False)[["Name", "Attendance"]].head(10))

    print("\n--- Sorted by Study Hours (Descending) ---")
    print(df.sort_values("StudyHours", ascending=False)[["Name", "StudyHours"]].head(10))


def group_data(df: pd.DataFrame) -> None:
    print("\n" + "=" * 60)
    print("MODULE 8: GROUPING")
    print("=" * 60)

    print("\n--- Average Marks by Grade ---")
    print(df.groupby("Grade")["Marks"].mean().round(2).sort_index())

    print("\n--- Number of Students per Grade ---")
    print(df.groupby("Grade")["Marks"].count().sort_index())

    print("\n--- Average Attendance by Grade ---")
    print(df.groupby("Grade")["Attendance"].mean().round(2).sort_index())


def statistical_analysis(df: pd.DataFrame) -> None:
    print("\n" + "=" * 60)
    print("MODULE 9: STATISTICAL ANALYSIS")
    print("=" * 60)

    numeric_cols = ["StudyHours", "Attendance", "Marks"]

    print("\n--- Mean ---")
    print(df[numeric_cols].mean().round(2))

    print("\n--- Median ---")
    print(df[numeric_cols].median().round(2))

    print("\n--- Mode ---")
    print(df[numeric_cols].mode().iloc[0])

    print("\n--- Standard Deviation ---")
    print(df[numeric_cols].std().round(2))

    print("\n--- Variance ---")
    print(df[numeric_cols].var().round(2))

    print("\n--- Correlation Matrix ---")
    print(df[numeric_cols].corr().round(2))
