from pathlib import Path

import pandas as pd


PROJECT_DIR = Path(__file__).resolve().parents[1]
DATASET_PATH = PROJECT_DIR / "dataset" / "cleaned_employee.csv"
KPI_RESULTS_PATH = PROJECT_DIR / "reporting" / "kpi_results.csv"

employee_data = pd.read_csv(DATASET_PATH)

total_employees = len(employee_data)
employees_left = int(employee_data["Leave or Not"].eq(1).sum())
employees_stayed = int(employee_data["Leave or Not"].eq(0).sum())
attrition_rate = employees_left / total_employees * 100
retention_rate = employees_stayed / total_employees * 100
average_age = employee_data["Age"].mean()
average_experience = employee_data["Experience in Current Domain"].mean()

kpi_rows = [
    {"KPI": "Total Employees", "Value": total_employees, "Formula": "COUNT(All Employee Records)"},
    {"KPI": "Employees Left", "Value": employees_left, "Formula": "COUNT(Leave or Not = 1)"},
    {"KPI": "Employees Stayed", "Value": employees_stayed, "Formula": "COUNT(Leave or Not = 0)"},
    {"KPI": "Attrition Rate", "Value": round(attrition_rate, 2), "Formula": "(Employees Left / Total Employees) x 100"},
    {"KPI": "Retention Rate", "Value": round(retention_rate, 2), "Formula": "(Employees Stayed / Total Employees) x 100"},
    {"KPI": "Average Age", "Value": round(average_age, 2), "Formula": "SUM(Age) / COUNT(Age)"},
    {"KPI": "Average Experience", "Value": round(average_experience, 2), "Formula": "SUM(Experience in Current Domain) / COUNT(Experience in Current Domain)"},
]

city_counts = employee_data["City"].value_counts().rename_axis("City").reset_index(name="City-wise Employee Count")
city_attrition = employee_data.groupby("City")["Leave or Not"].agg(["count", "sum", "mean"])
city_attrition = city_attrition.rename(columns={
    "count": "Employee Count",
    "sum": "Employees Left",
    "mean": "Attrition Rate",
})
city_attrition["Attrition Rate"] = (city_attrition["Attrition Rate"] * 100).round(2)

payment_attrition = employee_data.groupby("Payment Tier")["Leave or Not"].agg(["count", "sum", "mean"])
payment_attrition = payment_attrition.rename(columns={
    "count": "Employee Count",
    "sum": "Employees Left",
    "mean": "Attrition Rate",
})
payment_attrition["Attrition Rate"] = (payment_attrition["Attrition Rate"] * 100).round(2)

education_attrition = employee_data.groupby("Education")["Leave or Not"].agg(["count", "sum", "mean"])
education_attrition = education_attrition.rename(columns={
    "count": "Employee Count",
    "sum": "Employees Left",
    "mean": "Attrition Rate",
})
education_attrition["Attrition Rate"] = (education_attrition["Attrition Rate"] * 100).round(2)

age_attrition = employee_data.groupby("Age Group", observed=True)["Leave or Not"].agg(["count", "sum", "mean"])
age_attrition = age_attrition.rename(columns={
    "count": "Employee Count",
    "sum": "Employees Left",
    "mean": "Attrition Rate",
})
age_attrition["Attrition Rate"] = (age_attrition["Attrition Rate"] * 100).round(2)

experience_attrition = employee_data.groupby("Experience Group", observed=True)["Leave or Not"].agg(["count", "sum", "mean"])
experience_attrition = experience_attrition.rename(columns={
    "count": "Employee Count",
    "sum": "Employees Left",
    "mean": "Attrition Rate",
})
experience_attrition["Attrition Rate"] = (experience_attrition["Attrition Rate"] * 100).round(2)

bench_attrition = employee_data.groupby("Ever Benched")["Leave or Not"].agg(["count", "sum", "mean"])
bench_attrition = bench_attrition.rename(columns={
    "count": "Employee Count",
    "sum": "Employees Left",
    "mean": "Attrition Rate",
})
bench_attrition["Attrition Rate"] = (bench_attrition["Attrition Rate"] * 100).round(2)

joining_attrition = employee_data.groupby("Joining Year")["Leave or Not"].agg(["count", "sum", "mean"])
joining_attrition = joining_attrition.rename(columns={
    "count": "Employee Count",
    "sum": "Employees Left",
    "mean": "Attrition Rate",
})
joining_attrition["Attrition Rate"] = (joining_attrition["Attrition Rate"] * 100).round(2)

kpi_results = pd.DataFrame(kpi_rows)
city_counts.to_csv(PROJECT_DIR / "reporting" / "city_employee_counts.csv", index=False)
city_attrition.to_csv(PROJECT_DIR / "reporting" / "city_attrition.csv")
payment_attrition.to_csv(PROJECT_DIR / "reporting" / "payment_tier_attrition.csv")
education_attrition.to_csv(PROJECT_DIR / "reporting" / "education_attrition.csv")
age_attrition.to_csv(PROJECT_DIR / "reporting" / "age_attrition.csv")
experience_attrition.to_csv(PROJECT_DIR / "reporting" / "experience_attrition.csv")
bench_attrition.to_csv(PROJECT_DIR / "reporting" / "bench_attrition.csv")
joining_attrition.to_csv(PROJECT_DIR / "reporting" / "joining_year_attrition.csv")
kpi_results.to_csv(KPI_RESULTS_PATH, index=False)

print("OVERALL HR KPIs")
print(kpi_results.to_string(index=False))

print("\nCITY-WISE EMPLOYEE COUNT")
print(city_counts.to_string(index=False))

print("\nCITY-WISE ATTRITION")
print(city_attrition)

print("\nPAYMENT TIER ATTRITION")
print(payment_attrition)

print("\nEDUCATION ATTRITION")
print(education_attrition)

print("\nAGE GROUP ATTRITION")
print(age_attrition)

print("\nEXPERIENCE GROUP ATTRITION")
print(experience_attrition)

print("\nBENCH STATUS ATTRITION")
print(bench_attrition)

print("\nJOINING YEAR ATTRITION")
print(joining_attrition)

print(f"\nKPI RESULTS SAVED TO: {KPI_RESULTS_PATH}")
