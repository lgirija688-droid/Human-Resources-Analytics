# Exploratory Data Analysis Findings

## Dataset Used

The EDA uses `Employee_Analysis/dataset/cleaned_employee.csv`, containing 15 employee records and 12 columns after Milestone 3 preprocessing.

## 1. Education Analysis

- Bachelors: 11 employees
- Masters: 1 employee
- PhD: 3 employees
- The available employees are concentrated in the Bachelors category.

## 2. Joining Year Analysis

- 2013: 1 employee
- 2014: 4 employees
- 2015: 4 employees
- 2016: 1 employee
- 2017: 5 employees
- 2017 has the largest employee count in the visible data.

## 3. City Analysis

- Bangalore: 10 employees
- New Delhi: 3 employees
- Pune: 2 employees
- Bangalore has the largest workforce concentration.

## 4. Payment Tier Analysis

- Tier 1: 4 employees
- Tier 2: 1 employee
- Tier 3: 10 employees
- Tier 3 is the largest payment-tier group.

## 5. Age Analysis

- Average age: 32.87 years
- Median age: 34 years
- Minimum age: 22 years
- Maximum age: 40 years
- Range: 18 years
- Q1: 30 years
- Q3: 37.5 years

## 6. Gender Analysis

- Female: 8 employees
- Male: 7 employees
- The dataset is relatively evenly divided, with a small majority of females.

## 7. Ever Benched Analysis

All 15 visible employees have `Ever Benched = No`. No employee has the Yes status in this dataset snapshot.

## 8. Experience Analysis

- Average domain experience: 2.73 years
- Median: 3 years
- Minimum: 0 years
- Maximum: 5 years
- Experience distribution ranges from 0 to 5 years.

## 9. Attrition Analysis

- Stayed: 13 employees (86.67%)
- Left: 2 employees (13.33%)

## 10. Age vs Attrition

- 22-29: 4 employees, 2 left, 50.00% attrition
- 30-39: 9 employees, 0 left, 0.00% attrition
- 40+: 2 employees, 0 left, 0.00% attrition

The visible age-group pattern indicates that both left employees are in the 22-29 group. This is a snapshot finding and should not be treated as a causal relationship.

## 11. Payment Tier vs Attrition

- Tier 1: 4 employees, 1 left, 25.00% attrition
- Tier 2: 1 employee, 0 left, 0.00% attrition
- Tier 3: 10 employees, 1 left, 10.00% attrition

Tier 1 has the highest observed attrition rate. Its small group size requires caution.

## 12. Experience vs Attrition

- 0-1 Years: 4 employees, 2 left, 50.00% attrition
- 2-3 Years: 6 employees, 0 left, 0.00% attrition
- 4+ Years: 5 employees, 0 left, 0.00% attrition

Both left employees have 0 years of experience in the current domain.

## 13. City vs Attrition

- Bangalore: 10 employees, 1 left, 10.00% attrition
- New Delhi: 3 employees, 0 left, 0.00% attrition
- Pune: 2 employees, 1 left, 50.00% attrition

Pune has the highest observed attrition rate, based on two records.

## 14. Education vs Attrition

- Bachelors: 11 employees, 2 left, 18.18% attrition
- Masters: 1 employee, 0 left, 0.00% attrition
- PhD: 3 employees, 0 left, 0.00% attrition

Bachelors has the highest observed attrition rate in the available snapshot.

## 15. Correlation Analysis

The strongest observed correlations with `Leave or Not` are:

| Numerical Column Pair | Correlation |
|---|---:|
| Age / Leave or Not | -0.7584 |
| Experience in Current Domain / Leave or Not | -0.6832 |
| Joining Year / Leave or Not | -0.5327 |
| Payment Tier / Leave or Not | -0.1784 |

The negative values indicate that higher values in the listed employee attributes tend to correspond to lower observed attrition values in this snapshot. These values describe linear relationships and do not establish cause and effect.

## Statistical Measures

For all numerical columns, the EDA calculates:

- Mean
- Median
- Mode
- Standard deviation
- Variance
- Minimum
- Maximum
- Range
- First quartile (Q1)
- Second quartile (Q2)
- Third quartile (Q3)

## EDA Limitations

- The dataset contains only 15 records.
- Several attrition-rate groups contain very few employees.
- All visible `Ever Benched` values are `No`.
- Small category counts reduce the reliability of segment comparisons.
