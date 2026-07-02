"""
Module 1: Data Loading
Handles reading the CSV file and displaying basic information about it.
"""

import pandas as pd


def load_data(filepath: str) -> pd.DataFrame:
    """Read the dataset from a CSV file into a DataFrame."""
    df = pd.read_csv(filepath)
    return df


def show_basic_info(df: pd.DataFrame) -> None:
    """Display first/last records, shape, column names and dtypes."""
    print("\n" + "=" * 60)
    print("MODULE 1: DATA LOADING")
    print("=" * 60)

    print("\n--- First 5 Records ---")
    print(df.head(5))

    print("\n--- Last 5 Records ---")
    print(df.tail(5))

    print("\n--- Shape of Dataset (rows, columns) ---")
    print(df.shape)

    print("\n--- Column Names ---")
    print(list(df.columns))

    print("\n--- Data Types ---")
    print(df.dtypes)
