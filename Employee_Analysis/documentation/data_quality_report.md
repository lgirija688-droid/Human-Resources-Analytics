# Dataset Quality Report

## Quality Summary

| Quality Check | Result | Interpretation |
|---|---:|---|
| Total rows | 15 | Complete visible records in the provided dataset image |
| Total columns | 9 | All required dataset columns are present |
| Missing values | 0 | No missing values were found in the provided snapshot |
| Duplicate records | 0 | No fully duplicated rows were found |
| Numerical columns | 5 | Joining Year, Payment Tier, Age, Experience in Current Domain, Leave or Not |
| Categorical columns | 4 | Education, City, Gender, Ever Benched |

## Missing Values by Column

| Column | Missing Count |
|---|---:|
| Education | 0 |
| Joining Year | 0 |
| City | 0 |
| Payment Tier | 0 |
| Age | 0 |
| Gender | 0 |
| Ever Benched | 0 |
| Experience in Current Domain | 0 |
| Leave or Not | 0 |

## Duplicate Record Check

No duplicate records were identified using the complete row comparison.

## Column Validity

- The target column contains only 0 and 1.
- Numeric columns are read as integer data types.
- Categorical columns are read as string data types.
- Ever Benched has only the observed value No in this snapshot.

## Limitations

- The 15 rows are derived from the uploaded image and may be only a partial dataset if additional records exist outside the image.
- The data was not cleaned or modified.
- Dataset-quality conclusions are limited to the available visible records.
