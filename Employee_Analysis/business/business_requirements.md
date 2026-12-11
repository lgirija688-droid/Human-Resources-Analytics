# Business Requirements Document (BRD)

## Project Name
Employee Analysis

## Domain
Human Resources (HR)

## Project Type
Data Analytics

## Document Purpose
This document defines the business needs, scope, assumptions, questions, and success criteria for the Employee Analysis project. It is prepared for Milestone 1 and does not include implementation details or Python programs.

## Technology Environment
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- HTML
- CSS
- JavaScript

## Dataset Summary

The project uses the following employee dataset columns:

| Column | Description |
|---|---|
| Education | Employee education level |
| Joining Year | Year in which the employee joined |
| City | Employee work or assigned city |
| Payment Tier | Employee payment category |
| Age | Employee age |
| Gender | Employee gender |
| Ever Benched | Whether the employee has been benched |
| Experience in Current Domain | Employee experience in the current domain |
| Leave or Not | Attrition status: 0 means employee stays and 1 means employee leaves |

# 1. Business Overview

The Employee Analysis project supports HR data analysis by examining employee information and attrition patterns. The project is in the Human Resources domain and focuses on employee retention and workforce distribution.

The analysis uses available employee records to identify differences in attrition across education, joining year, city, payment tier, age, gender, bench status, and experience in the current domain. The results will help HR stakeholders understand workforce patterns and make evidence-based decisions.

# 2. Business Problem Statement

HR departments need to identify why employees leave and where workforce resources are concentrated. Without structured analysis, retention decisions may be based on limited or inconsistent information.

The following business problems are addressed:

- High or recurring employee attrition may increase replacement cost and workload.
- HR teams may not have clear information about the employee groups associated with higher attrition.
- Workforce distribution by city may be unclear.
- The relationship between employee attributes and retention may not be measured consistently.
- Management may not have simple metrics to monitor employee retention and attrition.
- HR teams may have difficulty comparing employee segments by education, age, payment tier, bench status, or experience.

# 3. Business Objectives

The main business objectives are:

1. Measure the total number of employees who stayed and left.
2. Calculate the overall attrition and retention rates.
3. Identify patterns in employee attrition using the available dataset columns.
4. Understand workforce distribution across cities.
5. Compare employee characteristics across those who stayed and left.
6. Support HR reporting with clear, consistent, and understandable metrics.
7. Provide business insights that can guide workforce planning and retention actions.
8. Present analysis results in a format that supports management decision-making.

# 4. Business Stakeholders

| Stakeholder | Responsibility |
|---|---|
| HR Manager | Reviews retention findings, approves HR actions, and uses results for workforce planning. |
| HR Department | Uses employee data to monitor retention, identify workforce trends, and plan HR initiatives. |
| Management | Reviews business outcomes, workforce risks, and the impact of attrition on organizational resources. |
| Team Leaders | Uses available workforce insights to understand team composition and employee retention concerns. |
| Business Analyst | Defines business requirements, maps HR questions to data fields, and validates business interpretations. |
| Data Analyst | Prepares the analysis, calculates KPIs, validates results, and communicates findings. |

# 5. Business Requirements

| Requirement ID | Business Requirement | Description | Priority |
|---|---|---|---|
| BR-01 | Employee record analysis | The system or analysis deliverables must include all available employee records in scope. | High |
| BR-02 | Attrition identification | The analysis must classify employee status using the Leave or Not target column, where 0 means stays and 1 means leaves. | High |
| BR-03 | Attrition KPI reporting | The analysis must calculate the number and percentage of employees who left. | High |
| BR-04 | Retention KPI reporting | The analysis must calculate the number and percentage of employees who stayed. | High |
| BR-05 | Workforce age analysis | The analysis must calculate and compare the average age for the employee population and relevant employee segments. | Medium |
| BR-06 | Workforce experience analysis | The analysis must calculate and compare average experience in the current domain. | Medium |
| BR-07 | City workforce analysis | The analysis must show employee counts by city. | High |
| BR-08 | Education analysis | The analysis must compare attrition across education categories. | Medium |
| BR-09 | Joining year analysis | The analysis must compare employee attrition and workforce counts by joining year. | Medium |
| BR-10 | Payment tier analysis | The analysis must compare attrition and employee distribution across payment tiers. | Medium |
| BR-11 | Gender analysis | The analysis must compare attrition and workforce counts across gender categories. | Medium |
| BR-12 | Bench status analysis | The analysis must compare attrition between employees who were benched and employees who were not. | Medium |
| BR-13 | Domain experience segmentation | The analysis must segment employees based on experience in the current domain and compare attrition outcomes. | Medium |
| BR-14 | Business questions and insights | The deliverables must answer the approved business questions using the available dataset columns. | High |
| BR-15 | Clear and consistent reporting | Results must include clear labels, consistent terminology, and calculations that can be reviewed by HR stakeholders. | High |

# 6. Business Questions

1. How many employees are in the dataset?
2. How many employees stayed and how many employees left?
3. What is the overall employee attrition rate?
4. What is the overall employee retention rate?
5. What is the average age of employees who stayed compared with employees who left?
6. What is the average experience in the current domain for employees who stayed and left?
7. Which city has the highest number of employees?
8. How does the number of employees vary across cities?
9. How does attrition differ by education level?
10. How does attrition vary by joining year?
11. How does attrition differ across payment tiers?
12. Is employee attrition different by gender?
13. Do benched employees have a higher or lower attrition rate than employees who were never benched?
14. How does employee attrition change across experience levels in the current domain?
15. Which employee segments show the highest attrition rates within the available dataset?
16. Is there a visible relationship between employee age and attrition?
17. Which cities have the highest employee attrition rates?
18. How are employees distributed by payment tier and city?
19. How does employee count change by joining year?
20. Which combinations of available attributes are associated with higher employee retention or attrition?

# 7. KPI Definitions

| KPI | Business Definition | Formula |
|---|---|---|
| Total Employees | Total number of employee records in the analysis dataset. | COUNT(All Employee Records) |
| Employees Left | Number of employees with Leave or Not equal to 1. | COUNT(Leave or Not = 1) |
| Employees Stayed | Number of employees with Leave or Not equal to 0. | COUNT(Leave or Not = 0) |
| Attrition Rate | Percentage of employees who left from the total employee population. | (Employees Left / Total Employees) x 100 |
| Retention Rate | Percentage of employees who stayed from the total employee population. | (Employees Stayed / Total Employees) x 100 |
| Average Age | Mean employee age in the selected population. | SUM(Age) / COUNT(Valid Age Records) |
| Average Experience | Mean experience in the current domain in the selected population. | SUM(Experience in Current Domain) / COUNT(Valid Experience Records) |
| City-wise Employee Count | Number of employee records in each city. | COUNT(Employee Records) grouped by City |

For segment-level KPI calculations, the same formulas must be applied after filtering by the selected attribute, such as education, city, payment tier, gender, bench status, or joining year.

# 8. Project Scope

## 8.1 In Scope

- Analysis of all provided employee dataset columns.
- Calculation of the KPI definitions in this BRD.
- Comparison of employee attrition across the available attributes.
- City-wise workforce distribution analysis.
- Identification of employee segments with different retention or attrition patterns.
- Professional presentation of business insights.
- Documentation suitable for real-world HR review.

## 8.2 Out of Scope

- Predicting individual employee departures.
- Employee identity tracking or individual profiling.
- Analysis of fields that are not included in the provided dataset.
- Replacement or collection of missing employee information.
- Salary amount analysis because the dataset provides only Payment Tier.
- Performance evaluation, compensation planning, and disciplinary decisions.
- HR policy creation or final approval of HR actions.
- Analysis of resignation reasons, manager feedback, workload, job satisfaction, or salary history.
- Employee medical, marital, personal, or protected demographic analysis beyond the provided Gender field.
- Python program development within Milestone 1.

# 9. Expected Business Outcomes

The analysis is expected to help HR departments:

- Obtain a clear view of workforce size, employee retention, and attrition.
- Identify cities and employee segments with higher attrition.
- Compare employee attributes across those who stayed and those who left.
- Improve workforce planning by using historical employee patterns.
- Support discussion with management using consistent KPI definitions.
- Identify areas that require further HR investigation.
- Develop retention actions based on observable patterns in the available data.
- Monitor changes in attrition and retention using repeatable metrics.

The project provides decision-support information. It does not by itself prove cause and effect or guarantee employee retention outcomes.

# 10. Business Assumptions

- The dataset represents the employee population included for the analysis.
- Leave or Not is the correct target column for employee attrition.
- Leave or Not value 0 represents an employee who stayed and value 1 represents an employee who left.
- Education, joining year, city, payment tier, age, gender, bench status, and domain experience are valid for analysis as available in the dataset.
- The Ever Benched field accurately identifies whether an employee has been benched.
- Records in the dataset are unique employee records unless data validation identifies duplicates.
- Numeric fields contain valid values or will be identified during later data validation.
- Category labels are consistent enough to group and compare employee records.
- Historical employee patterns may provide useful business insight but may not explain every future outcome.
- No additional employee attributes will be required for Milestone 1.

# 11. Project Limitations

- The dataset may not include the date of leaving, tenure, or reason for leaving.
- Attrition cannot be explained fully without fields such as workload, salary amount, manager information, performance, promotion history, or employee satisfaction.
- The available gender field may not explain all workforce diversity considerations.
- City is a limited geographic field and does not provide detailed office or location-level context.
- Payment Tier shows a category but does not provide exact pay amounts.
- Joining Year is available, but joining date and exit date are not.
- Experience in Current Domain is aggregated and does not show experience gained in different roles or employers.
- Ever Benched is a limited indicator and does not explain bench duration or frequency.
- The dataset may contain missing values, duplicate records, or inconsistent category labels.
- Correlation patterns do not establish cause and effect.
- The accuracy of business conclusions depends on the quality and completeness of the available data.

# 12. Project Success Criteria

The project will be considered successful when:

1. The complete BRD is approved for use by HR stakeholders.
2. All listed business requirements are traceable to a dataset column or approved KPI.
3. All required KPIs are defined with a clear and repeatable formula.
4. At least 10 business questions are defined using only the available dataset columns.
5. The project scope clearly separates in-scope and out-of-scope activities.
6. Stakeholder responsibilities and business assumptions are clearly documented.
7. Limitations are stated so that findings are not interpreted beyond the available data.
8. The document is complete, professionally structured, and saved in the requested location.
