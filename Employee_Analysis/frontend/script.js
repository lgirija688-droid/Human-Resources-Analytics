const apiEmployeesUrl = "/api/employees";
const apiKpisUrl = "/api/kpis";
let employeeData = [];
let charts = {};

function parseCsv(text) {
    const lines = text.trim().split(/\r?\n/);
    const headers = lines[0].split(",");

    return lines.slice(1).map((line) => {
        const values = line.split(",");
        return headers.reduce((record, header, index) => {
            record[header] = values[index];
            return record;
        }, {});
    });
}

function countBy(records, field) {
    return records.reduce((counts, record) => {
        counts[record[field]] = (counts[record[field]] || 0) + 1;
        return counts;
    }, {});
}

function average(records, field) {
    if (!records.length) return 0;
    const total = records.reduce((sum, record) => sum + Number(record[field]), 0);
    return total / records.length;
}

function populateFilter(field, elementId) {
    const values = [...new Set(employeeData.map((record) => record[field]))].sort();
    const select = document.getElementById(elementId);
    values.forEach((value) => {
        const option = document.createElement("option");
        option.value = value;
        option.textContent = value;
        select.appendChild(option);
    });
}

function getFilteredData() {
    const city = document.getElementById("cityFilter").value;
    const education = document.getElementById("educationFilter").value;
    const gender = document.getElementById("genderFilter").value;

    return employeeData.filter((record) => {
        return (city === "All" || record.City === city)
            && (education === "All" || record.Education === education)
            && (gender === "All" || record.Gender === gender);
    });
}

function createOrUpdateChart(chartId, type, labels, values, label, colors) {
    const canvas = document.getElementById(chartId);
    if (charts[chartId]) charts[chartId].destroy();

    charts[chartId] = new Chart(canvas, {
        type,
        data: {
            labels,
            datasets: [{
                label,
                data: values,
                backgroundColor: colors,
                borderColor: colors,
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: type !== "bar"
                }
            },
            scales: type === "bar" || type === "line" ? {
                y: {
                    beginAtZero: true,
                    ticks: {
                        precision: 0
                    }
                }
            } : {}
        }
    });
}

async function updateDashboard() {
    const records = getFilteredData();
    const total = records.length;
    const stayed = records.filter((record) => String(record["Leave or Not"]) === "0").length;
    const left = records.filter((record) => String(record["Leave or Not"]) === "1").length;
    const attritionRate = total ? (left / total * 100).toFixed(2) : "0.00";

    const city = document.getElementById("cityFilter").value;
    const education = document.getElementById("educationFilter").value;
    const gender = document.getElementById("genderFilter").value;
    const kpiParams = new URLSearchParams({
        city,
        education,
        gender
    });

    try {
        const kpiResponse = await fetch(`${apiKpisUrl}?${kpiParams.toString()}`);
        if (!kpiResponse.ok) throw new Error("KPI API request failed");
        const kpis = await kpiResponse.json();

        document.getElementById("totalEmployees").textContent = kpis.total_employees;
        document.getElementById("employeesStayed").textContent = kpis.employees_stayed;
        document.getElementById("employeesLeft").textContent = kpis.employees_left;
        document.getElementById("attritionRate").textContent = `${kpis.attrition_rate.toFixed(2)}%`;
    } catch (error) {
        document.getElementById("totalEmployees").textContent = total;
        document.getElementById("employeesStayed").textContent = stayed;
        document.getElementById("employeesLeft").textContent = left;
        document.getElementById("attritionRate").textContent = `${attritionRate}%`;
    }

    const cityCounts = countBy(records, "City");
    createOrUpdateChart(
        "cityChart",
        "bar",
        Object.keys(cityCounts),
        Object.values(cityCounts),
        "Employees",
        ["#2f6f9f", "#5b8db8", "#91b7d1"]
    );

    createOrUpdateChart(
        "attritionChart",
        "doughnut",
        ["Stayed", "Left"],
        [stayed, left],
        "Employees",
        ["#3a9d78", "#c95c54"]
    );

    const genderCounts = countBy(records, "Gender");
    createOrUpdateChart(
        "genderChart",
        "bar",
        Object.keys(genderCounts),
        Object.values(genderCounts),
        "Employees",
        ["#7b9e89", "#b16a62"]
    );

    const educationCounts = countBy(records, "Education");
    createOrUpdateChart(
        "educationChart",
        "bar",
        Object.keys(educationCounts),
        Object.values(educationCounts),
        "Employees",
        ["#4c78a8", "#f58518", "#54a24b"]
    );

    const paymentCounts = countBy(records, "Payment Tier");
    const paymentLabels = Object.keys(paymentCounts).sort();
    createOrUpdateChart(
        "paymentChart",
        "bar",
        paymentLabels,
        paymentLabels.map((label) => paymentCounts[label]),
        "Employees",
        ["#6b7db3", "#7ea6c7", "#a4c2a6"]
    );

    const ageCounts = countBy(records, "Age");
    const ageLabels = Object.keys(ageCounts).sort((a, b) => Number(a) - Number(b));
    createOrUpdateChart(
        "ageChart",
        "bar",
        ageLabels,
        ageLabels.map((label) => ageCounts[label]),
        "Employees",
        ["#e38b32"]
    );

    document.getElementById("employeeSummary").innerHTML = `
        <div class="summary-item"><span>Average Age</span><strong>${average(records, "Age").toFixed(2)} years</strong></div>
        <div class="summary-item"><span>Average Experience</span><strong>${average(records, "Experience in Current Domain").toFixed(2)} years</strong></div>
        <div class="summary-item"><span>Retention Rate</span><strong>${total ? ((stayed / total) * 100).toFixed(2) : "0.00"}%</strong></div>
        <div class="summary-item"><span>Filtered Records</span><strong>${total} of ${employeeData.length}</strong></div>
    `;
}

async function initializeDashboard() {
    try {
        const response = await fetch(apiEmployeesUrl);
        if (!response.ok) throw new Error(`API request failed: ${response.status}`);

        employeeData = await response.json();
        populateFilter("City", "cityFilter");
        populateFilter("Education", "educationFilter");
        populateFilter("Gender", "genderFilter");

        document.getElementById("datasetStatus").textContent =
            `${employeeData.length} employee records loaded`;

        ["cityFilter", "educationFilter", "genderFilter"].forEach((id) => {
            document.getElementById(id).addEventListener("change", updateDashboard);
        });

        document.getElementById("resetFilters").addEventListener("click", () => {
            document.getElementById("cityFilter").value = "All";
            document.getElementById("educationFilter").value = "All";
            document.getElementById("genderFilter").value = "All";
            updateDashboard();
        });

        updateDashboard();
    } catch (error) {
        document.getElementById("datasetStatus").textContent = "Dataset could not be loaded";
        document.getElementById("employeeSummary").textContent = error.message;
    }
}

initializeDashboard();
