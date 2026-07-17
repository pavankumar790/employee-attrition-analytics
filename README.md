# 👥 Employee Attrition Analytics Dashboard

An interactive Employee Attrition Analytics Dashboard built using **Python, Pandas, Plotly, and Streamlit** to analyze employee turnover, identify high-risk employee groups, and provide data-driven business recommendations.

The dashboard combines statistical analysis, interactive visualizations, and workforce planning insights to help HR professionals make informed retention decisions.

---

# 🌐 Live Demo

👉 **Streamlit App:** *(Add your deployed Streamlit link here)*

---

# 📌 Project Objectives

- Analyze employee attrition across demographic and organizational factors.
- Identify employee groups with higher attrition risk.
- Understand the impact of salary, overtime, experience, satisfaction, business travel, and other factors.
- Support workforce planning through experience analysis.
- Present findings through an interactive business dashboard.

---

# 🛠 Tech Stack

- Python
- Pandas
- NumPy
- Plotly
- Streamlit

---

# 📊 Dashboard Pages

## 🏠 Personal Attributes
Analysis based on:

- Age
- Gender
- Marital Status
- Distance From Home
- Education
- Education Field

---

## 💰 Compensation & Benefits

Analyze attrition using:

- Monthly Income
- Stock Option Level

---

## 📈 Experience & Career

Interactive analysis using:

- Years At Company
- Total Working Years
- Years In Current Role

Displays:

- Total Employees
- Employees Left
- Employees Remaining
- Attrition Rate

This page helps evaluate workforce experience before allocating critical projects.

---

## 🏢 Job & Organization

Includes analysis of:

- Department
- Job Role
- Job Level
- Business Travel
- Overtime

---

## 😊 Employee Satisfaction & Work Environment

Analyze employee satisfaction through:

- Job Satisfaction
- Environment Satisfaction
- Relationship Satisfaction
- Work-Life Balance
- Job Involvement

Also includes an Overall Employee Satisfaction Score.

---

## 📋 Executive Summary

Summarizes the major findings of the analysis along with important statistical notes.

---

## 💡 Business Recommendations

Provides actionable recommendations based on dashboard insights to improve employee retention.

---

# 📈 Key Insights

- Overall Attrition Rate: **16%**
- Employees aged **18–30** experience the highest attrition.
- Attrition decreases as salary increases.
- Employees working overtime are significantly more likely to leave.
- Frequent business travel is associated with higher attrition.
- Attrition decreases with increasing employee experience.
- Employee satisfaction has a strong negative relationship with attrition.
- Sales Representatives have the highest attrition among all job roles.
- Workforce experience analysis helps estimate experienced employees available within each job role.

---

# 💼 Business Recommendations

- Improve retention of early-career employees.
- Review compensation for lower salary bands.
- Reduce excessive overtime.
- Strengthen employee engagement initiatives.
- Focus retention strategies on high-risk job roles.
- Improve work-life balance.
- Review business travel policies.
- Support employees with long commuting distances.
- Encourage internal career growth.
- Use workforce experience analysis for succession planning and project staffing.

---

# ⚠️ Statistical Note

Some subgroup analyses are based on relatively small sample sizes. Therefore, percentages in certain categories should be interpreted with appropriate caution.

For detailed visualizations, confidence intervals, employee counts, and additional context, please explore the corresponding dashboard pages.

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/Employee-Attrition-Analytics.git
```

Move into the project

```bash
cd Employee-Attrition-Analytics
```

Install dependencies

```bash
pip install -r requirements.txt
```

or if using **uv**

```bash
uv sync
```

Run the dashboard

```bash
streamlit run main.py
```

---

# 📂 Project Structure

```
Employee-Attrition/
│
├── assets/
│
├── pages/
│   ├── 1personalattributes.py
│   ├── 2Compensation & Benefits.py
│   ├── 3Experience & Career.py
│   ├── 4Job & Organization.py
│   ├── 5Employee Satisfaction & Work Environment.py
│   ├── 6summary.py
│   └── 7Actions.py
│
├── utils/
│
├── main.py
├── Palo Alto Networks.csv
├── pyproject.toml
├── README.md
└── .python-version
```

---

# 📷 Dashboard Preview

> Add screenshots of each page here.

Suggested screenshots:

- Dashboard Home
- Personal Attributes
- Compensation & Benefits
- Experience & Career
- Job & Organization
- Employee Satisfaction
- Summary
- Actions

---

# 🚀 Future Improvements

- Machine Learning Attrition Prediction
- SHAP Feature Importance
- Employee Risk Score
- Attrition Forecasting
- Department-Level Prediction
- Automated PDF Report Generation

---

# 📄 Dataset

This project uses the **Palo Alto Networks Employee Attrition & Performance Dataset**, containing employee demographic, organizational, compensation, satisfaction, and attrition information.

---

# 👨‍💻 Author

**Pavan Kumar**

If you found this project useful, consider giving it a ⭐ on GitHub.