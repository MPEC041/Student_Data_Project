"""
Module 4: Data Transformation
Module 5: Data Filtering
"""

import pandas as pd


def assign_grade(marks: float) -> str:
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 40:
        return "D"
    else:
        return "F"


def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    """Add Grade, Result and Performance Score columns."""
    print("\n" + "=" * 60)
    print("MODULE 4: DATA TRANSFORMATION")
    print("=" * 60)

    data = df.copy()

    # Grade column
    data["Grade"] = data["Marks"].apply(assign_grade)

    # Result column (Pass if Marks >= 40, else Fail)
    data["Result"] = data["Marks"].apply(lambda m: "Pass" if m >= 40 else "Fail")

    # Performance Score: weighted combination of Marks, Attendance, Study Hours
    # Marks weighted 60%, Attendance 25%, Study Hours (scaled to 100) 15%
    study_hours_scaled = (data["StudyHours"] / data["StudyHours"].max()) * 100
    data["PerformanceScore"] = (
        data["Marks"] * 0.60 + data["Attendance"] * 0.25 + study_hours_scaled * 0.15
    ).round(2)

    print("\nNew columns added: Grade, Result, PerformanceScore")
    print(data[["Name", "Marks", "Grade", "Result", "PerformanceScore"]].head(10))

    return data


def filter_data(df: pd.DataFrame) -> dict:
    """
    Generate filtered datasets:
      - Top-performing students (Performance Score in top 10%)
      - Failed students
      - Students with attendance below 75%
      - Students studying more than 8 hours
    """
    print("\n" + "=" * 60)
    print("MODULE 5: DATA FILTERING")
    print("=" * 60)

    threshold = df["PerformanceScore"].quantile(0.90)
    top_performers = df[df["PerformanceScore"] >= threshold].sort_values(
        "PerformanceScore", ascending=False
    )
    failed_students = df[df["Result"] == "Fail"]
    low_attendance = df[df["Attendance"] < 75]
    high_study_hours = df[df["StudyHours"] > 8]

    print(f"\nTop-performing students (>= {threshold:.2f} score): {len(top_performers)}")
    print(f"Failed students: {len(failed_students)}")
    print(f"Students with attendance below 75%: {len(low_attendance)}")
    print(f"Students studying more than 8 hours: {len(high_study_hours)}")

    return {
        "top_performers": top_performers,
        "failed_students": failed_students,
        "low_attendance": low_attendance,
        "high_study_hours": high_study_hours,
    }
