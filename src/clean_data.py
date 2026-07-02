"""
Module 2: Data Inspection
Module 3: Data Cleaning
"""

import pandas as pd


def inspect_data(df: pd.DataFrame) -> None:
    """Find missing values, duplicates, descriptive stats, memory usage, info."""
    print("\n" + "=" * 60)
    print("MODULE 2: DATA INSPECTION")
    print("=" * 60)

    print("\n--- Missing Values (per column) ---")
    print(df.isnull().sum())

    print("\n--- Duplicate Records ---")
    print(f"Number of duplicate rows: {df.duplicated().sum()}")

    print("\n--- Descriptive Statistics ---")
    print(df.describe(include="all"))

    print("\n--- Memory Usage ---")
    print(df.memory_usage(deep=True))

    print("\n--- Summary Info ---")
    print(df.info())


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean the dataset:
      - Remove duplicate records
      - Handle missing values (Marks filled with mean)
      - Remove invalid entries (attendance 0-100, study hours >= 0, marks 0-100)
    """
    print("\n" + "=" * 60)
    print("MODULE 3: DATA CLEANING")
    print("=" * 60)

    cleaned = df.copy()
    initial_rows = len(cleaned)

    # 1. Remove duplicate records
    dup_count = cleaned.duplicated().sum()
    cleaned = cleaned.drop_duplicates()
    print(f"\nRemoved {dup_count} duplicate record(s).")

    # 2. Handle missing values -> fill Marks with mean
    missing_marks = cleaned["Marks"].isnull().sum()
    mean_marks = round(cleaned["Marks"].mean(), 2)
    cleaned["Marks"] = cleaned["Marks"].fillna(mean_marks)
    print(f"Filled {missing_marks} missing Marks value(s) with mean = {mean_marks}")

    # 3. Validate attendance (must be between 0 and 100)
    before = len(cleaned)
    cleaned = cleaned[(cleaned["Attendance"] >= 0) & (cleaned["Attendance"] <= 100)]
    print(f"Removed {before - len(cleaned)} row(s) with invalid Attendance values.")

    # 4. Validate study hours (must be between 0 and 24)
    before = len(cleaned)
    cleaned = cleaned[(cleaned["StudyHours"] >= 0) & (cleaned["StudyHours"] <= 24)]
    print(f"Removed {before - len(cleaned)} row(s) with invalid StudyHours values.")

    # 5. Validate marks (must be between 0 and 100)
    before = len(cleaned)
    cleaned = cleaned[(cleaned["Marks"] >= 0) & (cleaned["Marks"] <= 100)]
    print(f"Removed {before - len(cleaned)} row(s) with invalid Marks values.")

    cleaned = cleaned.reset_index(drop=True)
    print(f"\nRows before cleaning: {initial_rows}")
    print(f"Rows after cleaning : {len(cleaned)}")

    return cleaned


def save_cleaned_data(df: pd.DataFrame, output_path: str) -> None:
    df.to_csv(output_path, index=False)
    print(f"\nCleaned dataset saved to: {output_path}")
