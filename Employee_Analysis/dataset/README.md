# Employee Dataset

Employee-level CSV files are intentionally not included in this public repository.
Place an authorized `raw_employee.csv` in this directory before running
`backend/data_preprocessing.py`. The cleaned file is generated locally by that
script and is required by the dashboard and analysis scripts.

Expected source columns:

`Education, Joining Year, City, Payment Tier, Age, Gender, Ever Benched, Experience in Current Domain, Leave or Not`

The target values are `0` for stayed and `1` for left.
