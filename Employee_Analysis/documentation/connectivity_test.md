# Backend and Frontend Connectivity Test

## Test Result

Milestone 8 connectivity was tested locally using Flask on port 5000.
The running server returned HTTP 200 for `/`, `/api/employees`, and `/api/kpis`.

## Test Cases

| Test | Validation |
|---|---|
| Dashboard route | `/` returns the Employee Analysis dashboard |
| Employee endpoint | `/api/employees` returns 15 JSON records |
| KPI endpoint | `/api/kpis` returns overall employee counts and rates |
| Filtered KPI endpoint | City, education, and gender query parameters filter the result |
| City endpoint | `/api/city-analysis` returns grouped city counts |
| Attrition endpoint | `/api/attrition` returns stayed and left counts |
| Education endpoint | `/api/education` returns employee and attrition values |
| Payment endpoint | `/api/payment-tier` returns employee and attrition values |
| Gender endpoint | `/api/gender` returns grouped gender counts |
| Frontend fetch | Dashboard JavaScript fetches `/api/employees` from the same Flask server |

## Expected Validation Values

- Total employees: 15
- Employees stayed: 13
- Employees left: 2
- Attrition rate: 13.33%
- Retention rate: 86.67%
- Average age: 32.87
- Average experience: 2.73

## Run Command

```powershell
cd "C:\Users\ELCOT\Desktop\project 2"
.\venv\Scripts\python.exe .\Employee_Analysis\backend\app.py
```

Open `http://127.0.0.1:5000`.
