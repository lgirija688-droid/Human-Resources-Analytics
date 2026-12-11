# Dataset Overview

## Dataset Purpose

This dataset is used to understand employee characteristics and employee attrition for the Employee Analysis project. The target column is **Leave or Not**, where 0 means the employee stayed and 1 means the employee left.

## Data Source

The records were preserved from the provided employee data image.

- Raw dataset: `Employee_Analysis/dataset/raw_employee.csv`
- Development sample: `Employee_Analysis/dataset/sample_employee.csv`
- Dataset size: 15 records and 9 columns

## Dataset Structure

| Item | Result |
|---|---:|
| Number of rows | 15 |
| Number of columns | 9 |
| Numerical columns | 5 |
| Categorical columns | 4 |

## Numerical Statistical Summary

| Column | Count | Mean | Standard Deviation | Minimum | 25% | Median | 75% | Maximum |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Joining Year | 15 | 2015.33 | 1.40 | 2013 | 2014 | 2015 | 2017 | 2017 |
| Payment Tier | 15 | 2.27 | 0.88 | 1 | 2 | 3 | 3 | 3 |
| Age | 15 | 32.27 | 5.70 | 22 | 29 | 32 | 36 | 40 |
| Experience in Current Domain | 15 | 2.80 | 1.52 | 0 | 1.5 | 3 | 4 | 5 |
| Leave or Not | 15 | 0.13 | 0.35 | 0 | 0 | 0 | 0 | 1 |

## Categorical Statistical Summary

| Column | Unique | Top | Frequency |
|---|---:|---|---:|
| Education | 3 | Bachelors | 11 |
| City | 3 | Bangalore | 10 |
| Gender | 2 | Female | 8 |
| Ever Benched | 1 | No | 15 |

## Target Column Analysis

| Leave or Not | Meaning | Employee Count | Percentage |
|---|---|---:|---:|
| 0 | Stayed | 13 | 86.67% |
| 1 | Left | 2 | 13.33% |

## Initial Interpretation

- The snapshot contains 15 employee records.
- The majority of employees, 86.67%, stayed.
- There are no Ever Benched values marked as Yes in the available snapshot.
- Bangalore has the largest visible employee count.
- Bachelors is the most common education category.

No data values were cleaned, replaced, removed, or modified in Milestone 2.
