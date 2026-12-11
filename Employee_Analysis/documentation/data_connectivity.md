# Data Connectivity Documentation

## Raw to Cleaned Data

`raw_employee.csv`

→ `data_preprocessing.py`

→ `cleaned_employee.csv`

The raw file is retained unchanged. The cleaned copy contains original fields plus three derived fields.

## Cleaned Data to Analysis

`cleaned_employee.csv`

→ `dataset_understanding.py`

→ `eda.py`

→ `business_analysis.py`

→ CSV and Markdown reporting outputs

## Cleaned Data to Visualization

`cleaned_employee.csv`

→ `visualization.py`

→ PNG charts in `reporting/charts/`

## Cleaned Data to Backend

`cleaned_employee.csv`

→ Flask `app.py`

→ JSON API endpoints

## API to Frontend

Browser

→ JavaScript `fetch()`

→ `/api/employees`

→ `/api/kpis`

→ Chart.js and dashboard HTML/CSS

## Frontend Filters

City, education, and gender selections are included as URL query parameters. The Flask API applies matching filters to the Pandas DataFrame before calculating responses.

## Connectivity Rules

- The Flask server must run on port 5000.
- Frontend requests use same-server relative API paths.
- The cleaned CSV is the dashboard and API data source.
- KPI calculations should remain consistent across Python and API results.
