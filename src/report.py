"""
Module 10: Report Generation
Module 11: Export Data
"""

import pandas as pd


def generate_report(df: pd.DataFrame, analysis: dict, output_path: str) -> pd.DataFrame:
    """Build a final summary report and save it as report.csv"""
    print("\n" + "=" * 60)
    print("MODULE 10: REPORT GENERATION")
    print("=" * 60)

    total_students = len(df)
    passed = (df["Result"] == "Pass").sum()
    failed = (df["Result"] == "Fail").sum()
    grade_dist = analysis["grade_distribution"]

    report_rows = [
        {"Metric": "Total Students", "Value": total_students},
        {"Metric": "Number of Passed Students", "Value": passed},
        {"Metric": "Number of Failed Students", "Value": failed},
        {"Metric": "Highest Marks", "Value": analysis["highest_marks"]},
        {"Metric": "Lowest Marks", "Value": analysis["lowest_marks"]},
        {"Metric": "Average Marks", "Value": analysis["average_marks"]},
        {"Metric": "Average Attendance", "Value": analysis["average_attendance"]},
    ]

    for grade in sorted(grade_dist.keys()):
        report_rows.append(
            {"Metric": f"Grade {grade} Count", "Value": grade_dist[grade]}
        )

    report_df = pd.DataFrame(report_rows)
    report_df.to_csv(output_path, index=False)

    print("\n--- Final Report ---")
    print(report_df.to_string(index=False))
    print(f"\nReport saved to: {output_path}")

    return report_df


def export_filtered_datasets(filtered: dict, output_dir: str) -> None:
    """Module 11: Export Data - save filtered datasets to CSV files."""
    print("\n" + "=" * 60)
    print("MODULE 11: EXPORT DATA")
    print("=" * 60)

    filtered["top_performers"].to_csv(f"{output_dir}/toppers.csv", index=False)
    print(f"Saved: {output_dir}/toppers.csv ({len(filtered['top_performers'])} rows)")

    filtered["failed_students"].to_csv(f"{output_dir}/failed_students.csv", index=False)
    print(f"Saved: {output_dir}/failed_students.csv ({len(filtered['failed_students'])} rows)")

    filtered["low_attendance"].to_csv(f"{output_dir}/low_attendance_students.csv", index=False)
    print(f"Saved: {output_dir}/low_attendance_students.csv ({len(filtered['low_attendance'])} rows)")

    filtered["high_study_hours"].to_csv(f"{output_dir}/high_study_hours_students.csv", index=False)
    print(f"Saved: {output_dir}/high_study_hours_students.csv ({len(filtered['high_study_hours'])} rows)")
