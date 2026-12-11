# Testing Documentation

## Testing Scope

Testing for this milestone covers dataset quality, Python script execution, report generation, API endpoints, and dashboard connectivity.

## Dataset Tests

| Test | Expected Result | Result |
|---|---|---|
| Raw dataset shape | 15 rows and 9 columns | Passed |
| Missing values | 0 | Passed |
| Duplicate records | 0 | Passed |
| Target values | 0 and 1 only | Passed |
| Cleaned dataset shape | 15 rows and 12 columns | Passed |

## Python Script Tests

| Script | Validation |
|---|---|
| `dataset_understanding.py` | Produces shape, types, summaries, missing values, duplicates, and target percentages |
| `data_preprocessing.py` | Creates cleaned CSV and no-missing-data validation |
| `eda.py` | Produces EDA CSV and printed statistical results |
| `business_analysis.py` | Produces KPI and segment CSV files |
| `visualization.py` | Produces eight PNG chart files |
| `app.py` | Passes Python compilation and Flask test-client checks |

## API Tests

| Endpoint | Expected Status |
|---|---|
| `/` | 200 |
| `/api/employees` | 200 |
| `/api/kpis` | 200 |
| `/api/city-analysis` | 200 |
| `/api/attrition` | 200 |
| `/api/education` | 200 |
| `/api/payment-tier` | 200 |
| `/api/gender` | 200 |

## KPI Validation

| KPI | Expected |
|---|---:|
| Total Employees | 15 |
| Employees Stayed | 13 |
| Employees Left | 2 |
| Attrition Rate | 13.33% |
| Retention Rate | 86.67% |
| Average Age | 32.87 |
| Average Experience | 2.73 |

## Frontend Validation

- HTML loads through the Flask dashboard route.
- CSS and JavaScript files are present.
- Employee filter controls are defined.
- KPI cards are connected to API values.
- Chart containers are included.
- Chart.js is loaded from CDN.

## Known Small-Dataset Limitation

The 15-record dataset causes small segment counts. Segments with 1 or 2 employees should not be treated as statistically stable.
