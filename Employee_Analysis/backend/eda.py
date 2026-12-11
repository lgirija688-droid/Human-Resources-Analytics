from pathlib import Path

import pandas as pd


PROJECT_DIR = Path(__file__).resolve().parents[1]
DATASET_PATH = PROJECT_DIR / "dataset" / "cleaned_employee.csv"
RESULTS_PATH = PROJECT_DIR / "reporting" / "eda_results.csv"

employee_data = pd.read_csv(DATASET_PATH)

numerical_columns = [
    "Joining Year",
    "Payment Tier",
    "Age",
    "Experience in Current Domain",
    "Leave or Not",
]

stat_rows = []
for column in numerical_columns:
    values = employee_data[column].dropna()
    stat_rows.append({
        "Column": column,
        "Mean": values.mean(),
        "Median": values.median(),
        "Mode": values.mode().iloc[0],
        "Standard Deviation": values.std(),
        "Variance": values.var(),
        "Minimum": values.min(),
        "Maximum": values.max(),
        "Range": values.max() - values.min(),
        "Q1": values.quantile(0.25),
        "Q2": values.quantile(0.50),
        "Q3": values.quantile(0.75),
    })

statistical_summary = pd.DataFrame(stat_rows)

distribution_columns = [
    "Education",
    "Joining Year",
    "City",
    "Payment Tier",
    "Age",
    "Gender",
    "Ever Benched",
    "Experience in Current Domain",
    "Leave or Not",
]

analysis_rows = []
for column in distribution_columns:
    for value, count in employee_data[column].value_counts(dropna=False).sort_index().items():
        analysis_rows.append({
            "Analysis": f"{column} distribution",
            "Group": str(value),
            "Employee Count": int(count),
        })

analysis_dimensions = [
    "Education",
    "Joining Year",
    "City",
    "Payment Tier",
    "Age Group",
    "Gender",
    "Ever Benched",
    "Experience Group",
]

for dimension in analysis_dimensions:
    grouped = employee_data.groupby(dimension, observed=True)["Leave or Not"].agg(["count", "sum", "mean"])
    grouped = grouped.rename(columns={"count": "Employee Count", "sum": "Employees Left", "mean": "Attrition Rate"})
    for value, row in grouped.iterrows():
        analysis_rows.append({
            "Analysis": f"{dimension} vs Attrition",
            "Group": str(value),
            "Employee Count": int(row["Employee Count"]),
            "Employees Left": int(row["Employees Left"]),
            "Attrition Rate": round(float(row["Attrition Rate"]) * 100, 2),
        })

correlation_matrix = employee_data[numerical_columns].corr()
for first_column in numerical_columns:
    for second_column in numerical_columns:
        analysis_rows.append({
            "Analysis": "Correlation",
            "Group": f"{first_column} / {second_column}",
            "Correlation": round(float(correlation_matrix.loc[first_column, second_column]), 4),
        })

eda_results = pd.DataFrame(analysis_rows)
statistical_summary.to_csv(RESULTS_PATH, index=False)

print("EDUCATION DISTRIBUTION")
print(employee_data["Education"].value_counts().sort_index())

print("\nJOINING YEAR DISTRIBUTION")
print(employee_data["Joining Year"].value_counts().sort_index())

print("\nCITY DISTRIBUTION")
print(employee_data["City"].value_counts().sort_index())

print("\nPAYMENT TIER DISTRIBUTION")
print(employee_data["Payment Tier"].value_counts().sort_index())

print("\nAGE DISTRIBUTION")
print(employee_data["Age"].describe())

print("\nGENDER DISTRIBUTION")
print(employee_data["Gender"].value_counts())

print("\nEVER BENCHED DISTRIBUTION")
print(employee_data["Ever Benched"].value_counts())

print("\nEXPERIENCE DISTRIBUTION")
print(employee_data["Experience in Current Domain"].value_counts().sort_index())

print("\nATTRITION DISTRIBUTION")
print(employee_data["Leave or Not"].value_counts().sort_index())

print("\nNUMERICAL STATISTICS")
print(statistical_summary.to_string(index=False))

print("\nAGE VS ATTRITION")
print(employee_data.groupby("Age Group", observed=True)["Leave or Not"].agg(["count", "sum", "mean"]))

print("\nPAYMENT TIER VS ATTRITION")
print(employee_data.groupby("Payment Tier")["Leave or Not"].agg(["count", "sum", "mean"]))

print("\nEXPERIENCE VS ATTRITION")
print(employee_data.groupby("Experience Group", observed=True)["Leave or Not"].agg(["count", "sum", "mean"]))

print("\nCITY VS ATTRITION")
print(employee_data.groupby("City")["Leave or Not"].agg(["count", "sum", "mean"]))

print("\nEDUCATION VS ATTRITION")
print(employee_data.groupby("Education")["Leave or Not"].agg(["count", "sum", "mean"]))

print("\nCORRELATION MATRIX")
print(correlation_matrix.round(4))

print(f"\nEDA STATISTICS SAVED TO: {RESULTS_PATH}")
