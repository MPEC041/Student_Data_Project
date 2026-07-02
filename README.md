# Student Performance Data Handling and Analysis System

A complete data lifecycle project built with Pandas: loading, cleaning,
transforming, analyzing, and exporting student performance data.

## Folder Structure
```
Student_Data_Project/
├── data/
│   └── student_dataset_v2.csv
├── output/
│   ├── cleaned_data.csv
│   ├── toppers.csv
│   ├── failed_students.csv
│   ├── low_attendance_students.csv
│   ├── high_study_hours_students.csv
│   ├── top_10_students.csv
│   ├── report.csv
│   ├── full_processed_data.xlsx
│   └── *.png (charts)
├── src/
│   ├── load_data.py      (Module 1 - Data Loading)
│   ├── clean_data.py     (Modules 2-3 - Inspection & Cleaning)
│   ├── transform.py      (Modules 4-5 - Transformation & Filtering)
│   ├── analyze.py        (Modules 6-9 - Analysis, Sorting, Grouping, Stats)
│   ├── report.py         (Modules 10-11 - Reporting & Export)
│   └── visualize.py      (Bonus - Matplotlib charts)
├── main.py
├── requirements.txt
└── README.md
```

## How to Run in VS Code

1. Open the `Student_Data_Project` folder in VS Code (`File > Open Folder`).
2. Open a terminal in VS Code (`` Ctrl+` ``).
3. Create/activate a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   venv\Scripts\activate      # Windows
   source venv/bin/activate   # macOS/Linux
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Run the project:
   ```bash
   python main.py
   ```
6. Check the `output/` folder for all generated CSVs, the Excel file, and charts.

## What the Pipeline Does

- **Module 1 (Data Loading):** Reads `student_dataset_v2.csv`, shows first/last
  rows, shape, columns, and dtypes.
- **Module 2 (Data Inspection):** Missing values, duplicates, descriptive
  stats, memory usage, `.info()`.
- **Module 3 (Data Cleaning):** Drops duplicates, fills missing `Marks` with
  the column mean, validates Attendance/StudyHours/Marks ranges, saves
  `cleaned_data.csv`.
- **Module 4 (Data Transformation):** Adds `Grade` (A-F), `Result`
  (Pass/Fail), and a weighted `PerformanceScore` (60% Marks, 25% Attendance,
  15% scaled Study Hours).
- **Module 5 (Data Filtering):** Produces top performers (top 10% by
  Performance Score), failed students, students with attendance < 75%, and
  students studying more than 8 hours/day.
- **Module 6 (Data Analysis):** Average/highest/lowest marks, average
  attendance & study hours, pass/fail percentage, grade distribution.
- **Module 7 (Sorting):** Students sorted by Marks, Attendance, Study Hours.
- **Module 8 (Grouping):** Average marks/attendance and student counts by
  grade, via `groupby()`.
- **Module 9 (Statistical Analysis):** Mean, median, mode, std dev, variance,
  correlation matrix.
- **Module 10 (Report Generation):** Aggregated summary saved to
  `report.csv`.
- **Module 11 (Export Data):** All required CSVs saved into `output/`.
- **Bonus:** Matplotlib charts (marks distribution, grade distribution,
  study hours vs marks, attendance vs marks), Excel export of the full
  processed dataset, and a Top 10 students by Performance Score CSV.

## Notes on This Dataset

- 1000 student records, no duplicate rows, no out-of-range values.
- 49 records had a missing `Marks` value — filled with the column mean
  (69.99).
- The lowest Marks value in the dataset is 40.0, and the pass threshold used
  here is Marks >= 40, so every student in this dataset passes (0 failures).
  You can tighten the pass threshold in `src/transform.py` (`transform_data`)
  if your institution uses a stricter cutoff (e.g. 50).
