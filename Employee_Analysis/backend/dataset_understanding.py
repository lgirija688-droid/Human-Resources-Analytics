from pathlib import Path

import pandas as pd


PROJECT_DIR = Path(__file__).resolve().parents[1]
DATASET_PATH = PROJECT_DIR / "dataset" / "raw_employee.csv"

employee_data = pd.read_csv(DATASET_PATH)

print("FIRST 10 ROWS")
print(employee_data.head(10).to_string(index=False))

print("\nLAST 10 ROWS")
print(employee_data.tail(10).to_string(index=False))

print("\nDATASET SHAPE")
print(employee_data.shape)

print("\nCOLUMN NAMES")
print(employee_data.columns.tolist())

print("\nDATA TYPES")
print(employee_data.dtypes)

print("\nDATASET INFORMATION")
employee_data.info()

print("\nNUMERICAL STATISTICAL SUMMARY")
print(employee_data.describe())

print("\nCATEGORICAL STATISTICAL SUMMARY")
print(employee_data.describe(include=["object", "str"]))

print("\nMISSING VALUES")
print(employee_data.isna().sum())

print("\nDUPLICATE RECORD COUNT")
print(employee_data.duplicated().sum())

numerical_columns = employee_data.select_dtypes(include="number").columns.tolist()
categorical_columns = employee_data.select_dtypes(include=["object", "str"]).columns.tolist()

print("\nNUMERICAL COLUMNS")
print(numerical_columns)

print("\nCATEGORICAL COLUMNS")
print(categorical_columns)

print("\nTARGET COLUMN VALUE COUNTS")
print(employee_data["Leave or Not"].value_counts().sort_index())

print("\nTARGET COLUMN PERCENTAGES")
target_percentages = employee_data["Leave or Not"].value_counts(normalize=True).mul(100).sort_index()
print(target_percentages.round(2))
