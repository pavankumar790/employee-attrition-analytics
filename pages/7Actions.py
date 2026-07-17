import streamlit as st
from utils.styles import load_css
import pandas as pd

load_css()

st.set_page_config(
    page_title="page title goes here",
    #page_icon="assets/icon.png", 
    layout="wide",
    initial_sidebar_state="collapsed")

st.title("Actions")




with st.expander("💡 Recommended Business Actions", expanded=True):

    st.markdown("""
### Recommended Actions

#### 1. Focus on Early-Career Employee Retention
- Introduce structured onboarding and mentorship programs for employees aged **18–30 years** and those in **Job Level 1**.
- Conduct regular check-ins during the first few years of employment to improve engagement and reduce early resignations.

---

#### 2. Review Compensation for Lower Salary Bands
- Employees in the lowest salary ranges exhibit the highest attrition.
- Review salary competitiveness, annual increments, and performance-based incentives for lower-income employees.

---

#### 3. Reduce Excessive Overtime
- Employees working overtime show significantly higher attrition.
- Monitor overtime hours, improve workload distribution, and encourage healthy work-life balance.

---

#### 4. Improve Employee Satisfaction
- Strengthen initiatives that improve:
    - Job Satisfaction
    - Environment Satisfaction
    - Relationship Satisfaction
    - Work-Life Balance
- Conduct periodic employee feedback surveys and address recurring concerns.

---

#### 5. Pay Special Attention to High-Risk Job Roles
- Prioritize retention strategies for:
    - Sales Representatives
    - Laboratory Technicians
    - Human Resources
    - Sales Executives
    - Research Scientists
- Investigate role-specific causes such as workload, career growth, compensation, or job expectations.

---

#### 6. Support Employees with Frequent Business Travel
- Review travel policies and employee well-being.
- Consider flexible work arrangements or reduce unnecessary travel where possible.

---

#### 7. Improve Retention of Employees Living Far from the Workplace
- Explore remote work, hybrid work, transportation support, or relocation assistance for employees with long commutes.

---

#### 8. Encourage Career Growth
- Employees with greater experience remain longer.
- Provide clear career progression, learning opportunities, promotions, and internal mobility programs.

---

#### 9. Strengthen Workforce Planning
- Use the **Experience & Career** analysis to monitor experienced employees remaining in each job role.
- Before allocating major projects, verify that sufficient experienced employees are available to maintain business continuity.

---

#### 10. Continuously Monitor High-Risk Employee Segments
- Build periodic HR dashboards to track attrition across:
    - Age Groups
    - Salary Bands
    - Job Roles
    - Overtime
    - Business Travel
    - Satisfaction Levels
- Early identification of high-risk groups enables proactive retention strategies instead of reactive hiring.
""")