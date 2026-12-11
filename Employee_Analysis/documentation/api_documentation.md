# API Documentation

## Base URL

`http://127.0.0.1:5000`

## Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/employees` | Returns employee records. |
| GET | `/api/kpis` | Returns filtered employee KPIs. |
| GET | `/api/city-analysis` | Returns employee counts by city. |
| GET | `/api/attrition` | Returns stayed and left counts. |
| GET | `/api/education` | Returns education counts and attrition rates. |
| GET | `/api/payment-tier` | Returns payment-tier counts and attrition rates. |
| GET | `/api/gender` | Returns employee counts by gender. |

## Filter Parameters

The following query parameters are supported where a filtered dataset is required:

- `city`
- `education`
- `gender`

Example:

`GET /api/kpis?city=Bangalore&education=Bachelors&gender=Male`

## /api/kpis Response Fields

- `total_employees`
- `employees_stayed`
- `employees_left`
- `attrition_rate`
- `retention_rate`
- `average_age`
- `average_experience`

## Data Source

The API reads `Employee_Analysis/dataset/cleaned_employee.csv`.
