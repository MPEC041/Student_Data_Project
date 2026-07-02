"""
Student Performance Data Handling and Analysis System
Main entry point - runs the full pipeline (Modules 1-11 + Bonus tasks).
"""

import os
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

from load_data import load_data, show_basic_info
from clean_data import inspect_data, clean_data, save_cleaned_data
from transform import transform_data, filter_data
from analyze import analyze_data, sort_data, group_data, statistical_analysis
from report import generate_report, export_filtered_datasets
from visualize import create_visualizations

DATA_PATH = os.path.join(os.path.dirname(__file__), "data", "student_dataset_v2.csv")
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "output")


def main(data_path: str = DATA_PATH, output_dir: str = OUTPUT_DIR) -> None:
    os.makedirs(output_dir, exist_ok=True)

    # Module 1: Data Loading
    df = load_data(data_path)
    show_basic_info(df)

    # Module 2: Data Inspection
    inspect_data(df)

    # Module 3: Data Cleaning
    cleaned_df = clean_data(df)
    save_cleaned_data(cleaned_df, os.path.join(output_dir, "cleaned_data.csv"))

    # Module 4: Data Transformation
    transformed_df = transform_data(cleaned_df)

    # Module 5: Data Filtering
    filtered = filter_data(transformed_df)

    # Module 6: Data Analysis
    analysis = analyze_data(transformed_df)

    # Module 7: Sorting
    sort_data(transformed_df)

    # Module 8: Grouping
    group_data(transformed_df)

    # Module 9: Statistical Analysis
    statistical_analysis(transformed_df)

    # Module 10: Report Generation
    generate_report(transformed_df, analysis, os.path.join(output_dir, "report.csv"))

    # Module 11: Export Data
    export_filtered_datasets(filtered, output_dir)

    # Bonus: Visualizations
    create_visualizations(transformed_df, output_dir)

    # Bonus: Export report in Excel format too
    try:
        transformed_df.to_excel(os.path.join(output_dir, "full_processed_data.xlsx"), index=False)
        print(f"\nBonus: Excel file saved to {output_dir}/full_processed_data.xlsx")
    except ImportError:
        print("\n(Skipping Excel export - openpyxl not installed)")

    # Bonus: Top 10 students by Performance Score
    print("\n" + "=" * 60)
    print("BONUS: TOP 10 STUDENTS BY PERFORMANCE SCORE")
    print("=" * 60)
    top10 = transformed_df.sort_values("PerformanceScore", ascending=False).head(10)
    print(top10[["ID", "Name", "Marks", "Attendance", "StudyHours", "PerformanceScore", "Grade"]].to_string(index=False))
    top10.to_csv(os.path.join(output_dir, "top_10_students.csv"), index=False)

    print("\n" + "=" * 60)
    print("PIPELINE COMPLETE - All outputs saved in:", output_dir)
    print("=" * 60)


if __name__ == "__main__":
    main()
