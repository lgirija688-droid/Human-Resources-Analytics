# Employee Analysis System Architecture

## Logical Architecture

```text
Raw Employee CSV
       |
       v
Pandas Preprocessing
       |
       v
Cleaned Employee CSV
       |
       +--> EDA and Business Analysis
       |         |
       |         v
       |    Reporting and Charts
       |
       v
Flask REST API
       |
       v
HTML/CSS/JavaScript Dashboard
       |
       v
Chart.js Visualizations
```

## Component Responsibilities

| Component | Responsibility |
|---|---|
| Raw CSV | Original source records |
| Data preprocessing | Validation and derived fields |
| EDA scripts | Statistical and relationship analysis |
| Business analysis | KPI and HR insights |
| Visualization scripts | Static PNG charts |
| Flask API | JSON data and KPI delivery |
| Frontend | User interface and interactions |
| Reporting | Business-readable documentation |

## Runtime Architecture

1. Flask starts on `127.0.0.1:5000`.
2. Flask serves `index.html`, CSS, and JavaScript.
3. JavaScript requests `/api/employees` and `/api/kpis`.
4. Flask loads the cleaned CSV using Pandas.
5. Query parameters filter employee records.
6. JSON results update KPI cards and charts.

## Storage Architecture

This project uses file-based CSV storage. No database is required for the current 15-record milestone scope.
