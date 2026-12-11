from pathlib import Path

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


PROJECT_DIR = Path(__file__).resolve().parents[1]
DATASET_PATH = PROJECT_DIR / "dataset" / "cleaned_employee.csv"
CHART_DIR = PROJECT_DIR / "reporting" / "charts"

CHART_DIR.mkdir(parents=True, exist_ok=True)
sns.set_theme(style="whitegrid")

employee_data = pd.read_csv(DATASET_PATH)


def save_chart(filename):
    plt.tight_layout()
    plt.savefig(CHART_DIR / filename, dpi=150, bbox_inches="tight")
    plt.close()


# 1. Bar chart: city-wise employee distribution
city_counts = employee_data["City"].value_counts().sort_values(ascending=False)
plt.figure(figsize=(8, 5))
sns.barplot(x=city_counts.index, y=city_counts.values, hue=city_counts.index, legend=False)
plt.title("City-wise Employee Distribution")
plt.xlabel("City")
plt.ylabel("Employee Count")
save_chart("01_city_employee_bar.png")

# 2. Pie chart: employee attrition status
attrition_counts = employee_data["Leave or Not"].value_counts().sort_index()
plt.figure(figsize=(7, 7))
plt.pie(
    attrition_counts.values,
    labels=["Stayed", "Left"],
    autopct="%1.1f%%",
    colors=["#4C78A8", "#F58518"],
    startangle=90,
)
plt.title("Employee Attrition Status")
save_chart("02_attrition_status_pie.png")

# 3. Line chart: joining-year employee and leaver counts
joining_analysis = employee_data.groupby("Joining Year")["Leave or Not"].agg(
    ["count", "sum"]
)
plt.figure(figsize=(8, 5))
plt.plot(joining_analysis.index, joining_analysis["count"], marker="o", label="Employees")
plt.plot(joining_analysis.index, joining_analysis["sum"], marker="o", label="Employees Left")
plt.title("Employee Count and Attrition by Joining Year")
plt.xlabel("Joining Year")
plt.ylabel("Employee Count")
plt.xticks(joining_analysis.index)
plt.legend()
save_chart("03_joining_year_line.png")

# 4. Scatter plot: age versus experience
plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=employee_data,
    x="Age",
    y="Experience in Current Domain",
    hue="Attrition Status",
    style="Attrition Status",
)
plt.title("Age versus Experience in Current Domain")
plt.xlabel("Age")
plt.ylabel("Experience in Current Domain")
save_chart("04_age_experience_scatter.png")

# 5. Histogram: employee age distribution
plt.figure(figsize=(8, 5))
sns.histplot(employee_data["Age"], bins=8, kde=True, color="#4C78A8")
plt.title("Employee Age Distribution")
plt.xlabel("Age")
plt.ylabel("Employee Count")
save_chart("05_age_histogram.png")

# 6. Heatmap: numerical correlation
numerical_columns = [
    "Joining Year",
    "Payment Tier",
    "Age",
    "Experience in Current Domain",
    "Leave or Not",
]
correlation_matrix = employee_data[numerical_columns].corr()
plt.figure(figsize=(8, 6))
sns.heatmap(
    correlation_matrix,
    annot=True,
    fmt=".2f",
    cmap="coolwarm",
    center=0,
)
plt.title("Numerical Correlation Heatmap")
save_chart("06_correlation_heatmap.png")

# 7. Box plot: age by attrition status
plt.figure(figsize=(8, 5))
sns.boxplot(
    data=employee_data,
    x="Attrition Status",
    y="Age",
    hue="Attrition Status",
    legend=False,
)
plt.title("Age Distribution by Attrition Status")
plt.xlabel("Attrition Status")
plt.ylabel("Age")
save_chart("07_age_attrition_box.png")

# 8. Count plot: education by attrition status
plt.figure(figsize=(8, 5))
sns.countplot(
    data=employee_data,
    x="Education",
    hue="Attrition Status",
)
plt.title("Education Distribution by Attrition Status")
plt.xlabel("Education")
plt.ylabel("Employee Count")
plt.legend(title="Status")
save_chart("08_education_attrition_count.png")

print(f"Created 8 charts in: {CHART_DIR}")
