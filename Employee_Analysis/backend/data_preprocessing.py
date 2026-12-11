from pathlib import Path

import pandas as pd


PROJECT_DIR = Path(__file__).resolve().parents[1]
RAW_DATASET_PATH = PROJECT_DIR / "dataset" / "raw_employee.csv"
CLEANED_DATASET_PATH = PROJECT_DIR / "dataset" / "cleaned_employee.csv"


def standardize_column_names(data):
    column_mapping = {
        "Paymentire": "Payment Tier",
        "Everbenced": "Ever Benched",
        "JoiningYear": "Joining Year",
        "Experience in Current Domain": "Experience in Current Domain",
        "Leave or Not": "Leave or Not",
    }
    data = data.rename(columns={column: column_mapping.get(column, column) for column in data.columns})
    data.columns = data.columns.str.strip()
    return data


def standardize_text_values(data):
    text_columns = data.select_dtypes(include=["object", "str"]).columns
    for column in text_columns:
        data[column] = data[column].astype("string").str.strip()

    education_mapping = {
        "PHD": "PhD",
        "Ph.D": "PhD",
        "Bachelors": "Bachelors",
        "Masters": "Masters",
    }
    if "Education" in data.columns:
        data["Education"] = data["Education"].replace(education_mapping)

    yes_no_mapping = {"Y": "Yes", "N": "No"}
    if "Ever Benched" in data.columns:
        data["Ever Benched"] = data["Ever Benched"].replace(yes_no_mapping)

    gender_mapping = {"M": "Male", "F": "Female"}
    if "Gender" in data.columns:
        data["Gender"] = data["Gender"].replace(gender_mapping)

    return data


def validate_and_convert_types(data):
    integer_columns = [
        "Joining Year",
        "Payment Tier",
        "Age",
        "Experience in Current Domain",
        "Leave or Not",
    ]
    for column in integer_columns:
        if column in data.columns:
            data[column] = pd.to_numeric(data[column], errors="raise").astype("int64")

    invalid_target = data.loc[~data["Leave or Not"].isin([0, 1])]
    if not invalid_target.empty:
        raise ValueError("Leave or Not contains values other than 0 or 1.")

    return data


def add_derived_columns(data):
    data["Attrition Status"] = data["Leave or Not"].map({0: "Stayed", 1: "Left"})

    data["Age Group"] = pd.cut(
        data["Age"],
        bins=[21, 29, 39, float("inf")],
        labels=["22-29", "30-39", "40+"],
        right=True,
    )

    data["Experience Group"] = pd.cut(
        data["Experience in Current Domain"],
        bins=[-1, 1, 3, float("inf")],
        labels=["0-1 Years", "2-3 Years", "4+ Years"],
        right=True,
    )
    return data


def detect_outliers(data, column):
    quartile_1 = data[column].quantile(0.25)
    quartile_3 = data[column].quantile(0.75)
    interquartile_range = quartile_3 - quartile_1
    lower_bound = quartile_1 - 1.5 * interquartile_range
    upper_bound = quartile_3 + 1.5 * interquartile_range
    outlier_mask = (data[column] < lower_bound) | (data[column] > upper_bound)
    return data.loc[outlier_mask, column].tolist(), lower_bound, upper_bound


raw_data = pd.read_csv(RAW_DATASET_PATH)

print("RAW DATASET SHAPE")
print(raw_data.shape)

missing_before = raw_data.isna().sum()
duplicates_before = raw_data.duplicated().sum()
print("\nMISSING VALUES BEFORE PREPROCESSING")
print(missing_before)
print("\nDUPLICATE RECORDS BEFORE PREPROCESSING")
print(duplicates_before)

cleaned_data = standardize_column_names(raw_data.copy())
cleaned_data = standardize_text_values(cleaned_data)
cleaned_data = validate_and_convert_types(cleaned_data)

duplicates_after = cleaned_data.duplicated().sum()
if duplicates_after:
    cleaned_data = cleaned_data.drop_duplicates()
print("\nDUPLICATE RECORDS AFTER VALIDATED DROP")
print(duplicates_after)

cleaned_data = add_derived_columns(cleaned_data)

print("\nOUTLIER CHECKS")
for numeric_column in ["Joining Year", "Payment Tier", "Age", "Experience in Current Domain"]:
    outliers, lower_bound, upper_bound = detect_outliers(cleaned_data, numeric_column)
    print(f"{numeric_column}: {outliers} (bounds: {lower_bound:.2f} to {upper_bound:.2f})")

print("\nCLEANED DATASET SHAPE")
print(cleaned_data.shape)

print("\nCLEANED DATASET DATA TYPES")
print(cleaned_data.dtypes)

print("\nCLEANED DATASET MISSING VALUES")
print(cleaned_data.isna().sum())

print("\nCLEANED DATASET DUPLICATE RECORDS")
print(cleaned_data.duplicated().sum())

cleaned_data.to_csv(CLEANED_DATASET_PATH, index=False)
print(f"\nCLEANED DATASET SAVED TO: {CLEANED_DATASET_PATH}")
