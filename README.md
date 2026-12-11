# Employee Analysis

## Overview

This project performs employee attrition and workforce distribution analysis for an HR analytics use case.

## Project Structure

- `Employee_Analysis/business/` - Business requirements
- `Employee_Analysis/dataset/` - Raw, sample, and cleaned CSV files
- `Employee_Analysis/backend/` - Python and Flask scripts
- `Employee_Analysis/frontend/` - Dashboard files
- `Employee_Analysis/reporting/` - Analysis reports, KPI files, and chart images
- `Employee_Analysis/documentation/` - Technical documentation

## Setup

```powershell
cd <project-root>
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

Employee-level CSV files are intentionally excluded from GitHub because they contain HR data.
To run the analysis locally, place authorized data files in `Employee_Analysis/dataset/`.
The Flask dashboard requires `cleaned_employee.csv` in that directory.

## Run the Dashboard

```powershell
.\venv\Scripts\python.exe .\Employee_Analysis\backend\app.py
```

Open `http://127.0.0.1:5000`.

## Key KPI Results

- Total Employees: 15
- Employees Stayed: 13
- Employees Left: 2
- Attrition Rate: 13.33%
- Retention Rate: 86.67%
- Average Age: 32.87
- Average Experience: 2.73
