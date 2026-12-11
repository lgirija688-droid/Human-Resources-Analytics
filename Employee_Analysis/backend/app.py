from pathlib import Path

import pandas as pd
from flask import Flask, jsonify, request, send_from_directory


PROJECT_DIR = Path(__file__).resolve().parents[1]
DATASET_PATH = PROJECT_DIR / "dataset" / "cleaned_employee.csv"
FRONTEND_DIR = PROJECT_DIR / "frontend"

app = Flask(__name__)


def load_employee_data():
    return pd.read_csv(DATASET_PATH)


def apply_filters(data):
    city = request.args.get("city")
    education = request.args.get("education")
    gender = request.args.get("gender")

    if city and city != "All":
        data = data[data["City"] == city]
    if education and education != "All":
        data = data[data["Education"] == education]
    if gender and gender != "All":
        data = data[data["Gender"] == gender]

    return data


def count_and_attrition(data, column):
    grouped = data.groupby(column, dropna=False)["Leave or Not"].agg(["count", "sum"])
    return [
        {
            "group": str(group),
            "employee_count": int(row["count"]),
            "employees_left": int(row["sum"]),
            "attrition_rate": round(float(row["sum"] / row["count"] * 100), 2),
        }
        for group, row in grouped.iterrows()
    ]


@app.route("/")
def dashboard():
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.route("/frontend/<path:filename>")
def frontend_files(filename):
    return send_from_directory(FRONTEND_DIR, filename)


@app.route("/api/employees")
def employees():
    data = apply_filters(load_employee_data())
    return jsonify(data.fillna("").to_dict(orient="records"))


@app.route("/api/kpis")
def kpis():
    data = apply_filters(load_employee_data())
    total = len(data)
    employees_left = int(data["Leave or Not"].eq(1).sum())
    employees_stayed = int(data["Leave or Not"].eq(0).sum())
    attrition_rate = round(employees_left / total * 100, 2) if total else 0.0
    retention_rate = round(employees_stayed / total * 100, 2) if total else 0.0

    return jsonify({
        "total_employees": total,
        "employees_stayed": employees_stayed,
        "employees_left": employees_left,
        "attrition_rate": attrition_rate,
        "retention_rate": retention_rate,
        "average_age": round(float(data["Age"].mean()), 2) if total else 0.0,
        "average_experience": (
            round(float(data["Experience in Current Domain"].mean()), 2)
            if total else 0.0
        ),
    })


@app.route("/api/city-analysis")
def city_analysis():
    data = apply_filters(load_employee_data())
    counts = data["City"].value_counts().sort_index()
    return jsonify([
        {"city": str(city), "employee_count": int(count)}
        for city, count in counts.items()
    ])


@app.route("/api/attrition")
def attrition():
    data = apply_filters(load_employee_data())
    stayed = int(data["Leave or Not"].eq(0).sum())
    left = int(data["Leave or Not"].eq(1).sum())
    return jsonify({"stayed": stayed, "left": left})


@app.route("/api/education")
def education():
    data = apply_filters(load_employee_data())
    return jsonify(count_and_attrition(data, "Education"))


@app.route("/api/payment-tier")
def payment_tier():
    data = apply_filters(load_employee_data())
    return jsonify(count_and_attrition(data, "Payment Tier"))


@app.route("/api/gender")
def gender():
    data = apply_filters(load_employee_data())
    counts = data["Gender"].value_counts().sort_index()
    return jsonify([
        {"gender": str(value), "employee_count": int(count)}
        for value, count in counts.items()
    ])


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
