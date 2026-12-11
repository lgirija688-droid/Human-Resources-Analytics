# Data Flow Documentation

## 1. Data Intake

The employee data begins in `dataset/raw_employee.csv`. The file contains 15 records and 9 source columns.

## 2. Data Understanding

`dataset_understanding.py` loads the raw file with Pandas and inspects structure, types, summaries, missing values, duplicates, and target percentages.

## 3. Data Preprocessing

`data_preprocessing.py`:

1. Loads the raw file.
2. Standardizes names and text values.
3. Validates numeric types.
4. Validates the target values.
5. Checks duplicates.
6. Reviews IQR outliers.
7. Creates derived fields.
8. Exports `cleaned_employee.csv`.

## 4. Exploratory Analysis

`eda.py` reads the cleaned file and calculates distributions, numerical statistics, group attrition, and correlations.

## 5. Business Analysis

`business_analysis.py` reads the cleaned file and calculates HR KPIs and segment-level findings.

## 6. Visualization

`visualization.py` reads the cleaned file and creates eight PNG charts.

## 7. Dashboard Data

The Flask API reads the cleaned file and returns JSON. The browser JavaScript requests employee records and KPI values, applies UI filters, and updates Chart.js components.

## 8. Reporting

CSV and Markdown outputs store analysis results for stakeholder review.
