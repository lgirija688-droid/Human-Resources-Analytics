# Python Function-Level Documentation

## data_preprocessing.py

### standardize_column_names

- Purpose: Replace known incorrect column names and remove extra outer whitespace.
- Input: Pandas DataFrame.
- Processing: Maps known variants such as `Paymentire` and `Everbenced`, then strips column names.
- Return value: DataFrame with standardized names.

### standardize_text_values

- Purpose: Standardize text values in categorical columns.
- Input: Pandas DataFrame.
- Processing: Trims whitespace and applies known education, bench-status, and gender mappings.
- Return value: DataFrame with consistent text values.

### validate_and_convert_types

- Purpose: Validate numeric data types and the target column.
- Input: Pandas DataFrame.
- Processing: Converts specified integer columns with `to_numeric` and checks that `Leave or Not` contains only 0 or 1.
- Return value: DataFrame with validated types.

### add_derived_columns

- Purpose: Add readable business fields derived from existing columns.
- Input: Pandas DataFrame.
- Processing: Creates `Attrition Status`, `Age Group`, and `Experience Group`.
- Return value: DataFrame containing original and derived columns.

### detect_outliers

- Purpose: Identify IQR-based outliers for a numeric column.
- Input: Pandas DataFrame and column name.
- Processing: Calculates Q1, Q3, IQR, and 1.5-IQR bounds.
- Return value: Outlier values, lower bound, and upper bound.

## eda.py

EDA in this script is primarily implemented through module-level processing rather than named reusable functions.

- Purpose: Calculate numerical statistics, distributions, segment attrition, and correlations.
- Input: `dataset/cleaned_employee.csv`.
- Processing: Loads the cleaned data and uses Pandas for descriptive and correlation analysis.
- Output: Printed analysis and `reporting/eda_results.csv`.

## business_analysis.py

Business-analysis calculations are implemented through module-level processing.

- Purpose: Calculate KPIs and segment-level attrition.
- Input: `dataset/cleaned_employee.csv`.
- Processing: Counts employees, calculates rates and averages, groups records, and exports KPI/segment CSV files.
- Output: Printed KPI results and CSV files in `reporting/`.

## visualization.py

### save_chart

- Purpose: Save an open Matplotlib chart and close the chart.
- Input: Output filename.
- Processing: Applies tight layout, saves at 150 DPI, and closes the active figure.
- Return value: None.

The chart generation is implemented through module-level sections that create each of the eight required chart types.

## app.py

### load_employee_data

- Purpose: Load the cleaned employee dataset for API requests.
- Input: None.
- Processing: Reads `dataset/cleaned_employee.csv` with Pandas.
- Return value: Employee DataFrame.

### apply_filters

- Purpose: Apply optional city, education, and gender query filters.
- Input: Pandas DataFrame.
- Processing: Reads Flask request arguments and applies matching filters.
- Return value: Filtered DataFrame.

### count_and_attrition

- Purpose: Calculate employee count and attrition rate for a category.
- Input: Pandas DataFrame and category column name.
- Processing: Groups records and aggregates count and `Leave or Not` sum.
- Return value: List of dictionaries containing group, count, left count, and attrition rate.

### dashboard

- Purpose: Serve the dashboard HTML.
- Input: Flask request.
- Processing: Sends `frontend/index.html`.
- Return value: HTTP HTML response.

### frontend_files

- Purpose: Serve frontend CSS and JavaScript files.
- Input: Requested filename.
- Processing: Sends the file from `frontend/`.
- Return value: HTTP file response.

### employees

- Purpose: Return employee records as JSON.
- Input: Optional city, education, and gender query parameters.
- Processing: Loads and filters the cleaned dataset.
- Return value: JSON employee-record list.

### kpis

- Purpose: Return total, stay, leave, attrition, retention, age, and experience metrics.
- Input: Optional city, education, and gender query parameters.
- Processing: Filters the dataset and calculates the metrics.
- Return value: JSON KPI object.

### city_analysis

- Purpose: Return employee counts by city.
- Input: Optional filter query parameters.
- Processing: Filters and groups by city.
- Return value: JSON city-count list.

### attrition

- Purpose: Return stayed and left counts.
- Input: Optional filter query parameters.
- Processing: Counts target-column values.
- Return value: JSON stayed and left object.

### education

- Purpose: Return education distribution and attrition.
- Input: Optional filter query parameters.
- Processing: Calls `count_and_attrition` using Education.
- Return value: JSON education list.

### payment_tier

- Purpose: Return payment-tier distribution and attrition.
- Input: Optional filter query parameters.
- Processing: Calls `count_and_attrition` using Payment Tier.
- Return value: JSON payment-tier list.

### gender

- Purpose: Return employee counts by gender.
- Input: Optional filter query parameters.
- Processing: Filters and groups by gender.
- Return value: JSON gender-count list.
