from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import Image, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


PROJECT_DIR = Path(__file__).resolve().parents[1]
REPORTING_DIR = PROJECT_DIR / "reporting"


def add_header_footer(canvas, document):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.drawString(30, 18, "Employee Analysis - Confidential HR Analytics")
    canvas.drawRightString(A4[0] - 30, 18, f"Page {document.page}")
    canvas.restoreState()


def create_final_report():
    output_path = REPORTING_DIR / "Employee_Analysis_Final_Report.pdf"
    doc = SimpleDocTemplate(
        str(output_path),
        pagesize=A4,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36,
    )

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        fontSize=24,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#18324a"),
        spaceAfter=20,
    )
    heading_style = styles["Heading2"]
    body_style = styles["BodyText"]

    story = [
        Spacer(1, 1.8 * inch),
        Paragraph("Employee Analysis", title_style),
        Paragraph("Final Business and Technical Report", styles["Heading3"]),
        Spacer(1, 0.4 * inch),
        Paragraph("Human Resources Data Analytics Project", body_style),
        Spacer(1, 0.2 * inch),
        Paragraph("Prepared for Milestone 10", body_style),
        PageBreak(),
        Paragraph("Executive Summary", heading_style),
        Paragraph(
            "This project analyzed 15 visible employee records to understand workforce distribution "
            "and employee attrition. The dataset contains 13 employees who stayed and 2 employees "
            "who left, resulting in an attrition rate of 13.33% and a retention rate of 86.67%.",
            body_style,
        ),
        Spacer(1, 8),
        Table(
            [
                ["KPI", "Result"],
                ["Total Employees", "15"],
                ["Employees Stayed", "13"],
                ["Employees Left", "2"],
                ["Attrition Rate", "13.33%"],
                ["Retention Rate", "86.67%"],
                ["Average Age", "32.87 years"],
                ["Average Experience", "2.73 years"],
            ],
            colWidths=[3.2 * inch, 2.2 * inch],
            style=TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#18324a")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#edf3f6")]),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
            ]),
        ),
        PageBreak(),
        Paragraph("Project Introduction", heading_style),
        Paragraph(
            "The Employee Analysis project is an HR data analytics application that studies employee "
            "attrition and workforce distribution using Education, Joining Year, City, Payment Tier, "
            "Age, Gender, Ever Benched, Experience in the Current Domain, and Leave or Not.",
            body_style,
        ),
        Spacer(1, 8),
        Paragraph("Business Requirements", heading_style),
        Paragraph(
            "The project provides workforce KPIs, segment-level attrition analysis, a dashboard, "
            "CSV and Markdown reporting, and Flask JSON API endpoints. It does not predict individual "
            "employee exits or infer causes outside the supplied data.",
            body_style,
        ),
        Spacer(1, 8),
        Paragraph("Dataset Description", heading_style),
        Paragraph(
            "The visible dataset contains 15 records and 9 source columns. Milestone 3 created a 12-column "
            "cleaned copy by validating types and adding Attrition Status, Age Group, and Experience Group.",
            body_style,
        ),
        PageBreak(),
        Paragraph("Preprocessing and Exploratory Data Analysis", heading_style),
        Paragraph(
            "The raw data contained no missing values or duplicate records. No IQR outliers were detected "
            "among Joining Year, Payment Tier, Age, and Experience. The target column contains only 0 and 1.",
            body_style,
        ),
        Spacer(1, 8),
        Paragraph("Business Findings", heading_style),
        Paragraph("Pune has 50.00% observed attrition in 2 employees.", body_style),
        Paragraph("Payment Tier 1 has 25.00% observed attrition in 4 employees.", body_style),
        Paragraph("The 22-29 age group has 50.00% observed attrition in 4 employees.", body_style),
        Paragraph("The 0-1 year experience group has 50.00% observed attrition in 4 employees.", body_style),
        Paragraph("Bachelors has 18.18% observed attrition in 11 employees.", body_style),
        Spacer(1, 8),
        Paragraph(
            "All findings are descriptive and affected by the small dataset. Segment percentages should "
            "always be reviewed alongside employee counts.",
            body_style,
        ),
        PageBreak(),
        Paragraph("Visualization Summary", heading_style),
    ]

    chart_names = [
        "01_city_employee_bar.png",
        "02_attrition_status_pie.png",
        "04_age_experience_scatter.png",
        "06_correlation_heatmap.png",
    ]
    for chart_name in chart_names:
        chart_path = REPORTING_DIR / "charts" / chart_name
        if chart_path.exists():
            story.append(Image(str(chart_path), width=6.8 * inch, height=4.1 * inch))
            story.append(Spacer(1, 8))

    story.extend([
        PageBreak(),
        Paragraph("Business Recommendations", heading_style),
        Paragraph("1. Review early employee support, onboarding, and mentoring.", body_style),
        Paragraph("2. Monitor small high-attrition segments without making individual decisions.", body_style),
        Paragraph("3. Review Payment Tier 1 and Pune workforce patterns with additional HR data.", body_style),
        Paragraph("4. Validate findings using a larger employee population and longer reporting period.", body_style),
        Paragraph("5. Use consistent attrition and retention formulas for recurring reviews.", body_style),
        Spacer(1, 12),
        Paragraph("Dashboard and Architecture", heading_style),
        Image(
            str(REPORTING_DIR / "Dashboard_Screenshot.png"),
            width=6.8 * inch,
            height=4.7 * inch,
        ),
        Spacer(1, 8),
        Paragraph(
            "The dashboard uses HTML, CSS, JavaScript, and Chart.js. Flask provides JSON APIs and serves "
            "the frontend. The cleaned CSV is the current file-based data source.",
            body_style,
        ),
        Paragraph("Testing and Conclusion", heading_style),
        Paragraph(
            "Dataset, preprocessing, EDA, KPI, visualization, API, and connectivity tests passed for the "
            "15-record dataset. The project provides a complete Milestone 1 through 10 reporting package.",
            body_style,
        ),
    ])

    doc.build(story, onFirstPage=add_header_footer, onLaterPages=add_header_footer)
    return output_path


def create_insights_report():
    output_path = REPORTING_DIR / "Employee_Analysis_Insights.pdf"
    doc = SimpleDocTemplate(
        str(output_path),
        pagesize=A4,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36,
    )
    styles = getSampleStyleSheet()
    story = [
        Paragraph("Employee Analysis Insights", styles["Title"]),
        Spacer(1, 12),
        Paragraph("Executive HR Insights", styles["Heading2"]),
        Paragraph("Overall attrition is 13.33%, with 2 employees left from 15.", styles["BodyText"]),
        Paragraph("Pune: 50.00% observed attrition, based on 2 employees.", styles["BodyText"]),
        Paragraph("Age 22-29: 50.00% observed attrition, based on 4 employees.", styles["BodyText"]),
        Paragraph("Experience 0-1 years: 50.00% observed attrition, based on 4 employees.", styles["BodyText"]),
        Paragraph("Payment Tier 1: 25.00% observed attrition, based on 4 employees.", styles["BodyText"]),
        Paragraph("Bachelors: 18.18% observed attrition, based on 11 employees.", styles["BodyText"]),
        Spacer(1, 12),
        Paragraph("Recommendations", styles["Heading2"]),
        Paragraph("Strengthen early onboarding and mentoring support.", styles["BodyText"]),
        Paragraph("Monitor high-attrition segments by employee count and trend.", styles["BodyText"]),
        Paragraph("Validate patterns with more employee records.", styles["BodyText"]),
        Paragraph("Do not use population results for individual employment decisions.", styles["BodyText"]),
        Spacer(1, 12),
        Paragraph("Limitation", styles["Heading2"]),
        Paragraph(
            "The 15-record snapshot is too small to establish causal relationships or stable segment benchmarks.",
            styles["BodyText"],
        ),
    ]
    doc.build(story, onFirstPage=add_header_footer, onLaterPages=add_header_footer)
    return output_path


if __name__ == "__main__":
    final_path = create_final_report()
    insights_path = create_insights_report()
    print(f"Final report: {final_path}")
    print(f"Insights report: {insights_path}")
