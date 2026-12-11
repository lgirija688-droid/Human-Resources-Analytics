# Data Preprocessing Report

## 1. Source and Output

- Raw dataset: `Employee_Analysis/dataset/raw_employee.csv`
- Cleaned dataset: `Employee_Analysis/dataset/cleaned_employee.csv`
- Processing approach: Copy the raw data, validate and standardize it, add derived business fields, and export the cleaned copy.
- The raw dataset was not overwritten.

## 2. Missing Values

The raw dataset contains 0 missing values across all 9 columns. Therefore, no missing-value imputation or row removal was required.

## 3. Duplicate Records

The raw dataset contains 0 duplicate records. Therefore, no duplicate rows were removed.

## 4. Column Name Standardization

The dataset already contains the required names. The preprocessing script also checks and corrects known naming variants:

- `Paymentire` to `Payment Tier`
- `Everbenced` to `Ever Benched`
- `JoiningYear` to `Joining Year`

All column names were stripped of extra outer whitespace.

## 5. Text Value Standardization

The script trims whitespace from text fields. It also standardizes:

- `PHD`, `Ph.D`, and `PHD`-style education values to `PhD`
- `Y` and `N` in bench status to `Yes` and `No`
- `M` and `F` in gender to `Male` and `Female`

For the available snapshot, the only actual text change is `PHD` to `PhD`.

## 6. Data Type Validation

The following columns are validated as integer values:

- Joining Year
- Payment Tier
- Age
- Experience in Current Domain
- Leave or Not

The `Leave or Not` column is validated to contain only 0 or 1.

## 7. Derived Columns

| New Column | Source | Description |
|---|---|---|
| Attrition Status | Leave or Not | 0 becomes `Stayed`; 1 becomes `Left`. |
| Age Group | Age | 22-29, 30-39, or 40+. |
| Experience Group | Experience in Current Domain | 0-1 Years, 2-3 Years, or 4+ Years. |

These are derived fields and do not replace the original columns.

## 8. Outlier Review

Outliers were identified using the IQR method. The 15-record snapshot does not provide enough evidence to remove observations. No outlier rows were removed.

## 9. Encoding Decision

Categorical variables are retained in readable text form in `cleaned_employee.csv`. Encoding is not applied to the cleaned CSV because it is not required for this milestone's data quality validation. Encoding can be performed in later modeling or analysis work after confirming the required encoding method.

## 10. Cleaned Dataset Validation

- Expected rows: 15
- Expected columns: 12
- Missing values: 0
- Duplicate records: 0
- Target values: 0 and 1 only
- Raw dataset: preserved
