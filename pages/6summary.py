import streamlit as st
from utils.styles import load_css
import pandas as pd

load_css()

st.set_page_config(
    page_title="page title goes here",
    #page_icon="assets/icon.png", 
    layout="wide",
    initial_sidebar_state="collapsed")

st.title("Summary")

with st.expander("📋 Executive Summary & Key Insights", expanded=True):

    st.markdown("""
### Executive Summary

1. **Overall Attrition**
   - The overall attrition rate is **16%**, with **237 employees leaving** out of **1,470 employees**.

2. **Age**
   - Employees aged **18–30 years** experience the highest attrition (**26%**). Attrition steadily decreases with increasing age.

3. **Gender & Marital Status**
   - Across both genders, **single employees** exhibit higher attrition than married employees.
   - Single females have an attrition rate of **23%**, while single males have **26%**.
   - Overall, male attrition is approximately **2% higher** than female attrition.

4. **Distance from Home**
   - Attrition increases as commuting distance increases, ranging from **13%** for employees living within **0–3 km** to **22%** for employees living more than **20 km** from work.

5. **Monthly Income**
   - Attrition decreases as salary increases.
   - Employees earning **₹1k–2.5k** show the highest attrition (**30%**), while those earning **₹10k–19k** have the lowest attrition (**6%**).

6. **Stock Options**
   - Attrition follows the same decreasing trend with increasing salary regardless of stock option level, indicating salary has a stronger relationship with attrition than stock options.

7. **Experience**
   - Attrition decreases as both **Years at Company** and **Total Working Years** increase.
   - The largest reduction (approximately **10 percentage points**) occurs between the earliest experience groups.

8. **Young Employees in Entry-Level Positions**
   - Within **Job Level 1**, employees aged **18–30 years** exhibit the highest attrition (**34%**), suggesting early-career employees are more likely to leave.

9. **Job Roles**
   - **Sales Representatives**, **Laboratory Technicians**, and **Human Resources** have attrition rates above **20%**.
   - **Sales Executives** and **Research Scientists** also experience relatively high attrition (above **15%**).
   - **Sales Representatives** have the highest attrition rate (**26%**).

10. **Business Travel**
    - Attrition increases with travel frequency.
    - Employees who travel **frequently** have the highest attrition (**25%**), while employees who **do not travel** have the lowest (**8%**).

11. **Education Field**
    - **Life Sciences:** Attrition remains relatively consistent across education levels.
    - **Medical:** Attrition generally decreases as education level increases.
    - **Marketing:** Employees with Education Level 4 exhibit noticeably lower attrition than those with Level 3.
    - **Technical Degree:** A similar reduction in attrition is observed from Education Level 3 to Level 4.

12. **Job Involvement**
    - Attrition decreases as employee job involvement increases.

13. **Employee Satisfaction**
    - The overall employee satisfaction score, calculated using **Job Satisfaction, Environment Satisfaction, Work-Life Balance, and Relationship Satisfaction**, is **63.5%**.

14. **Satisfaction Metrics**
    - Across all satisfaction dimensions, attrition consistently decreases as employee satisfaction increases.

15. **Overtime**
    - Employees working overtime experience substantially higher attrition, with approximately a **20 percentage point** increase compared with employees who do not work overtime.

16. **Experienced Workforce Availability**
    - The interactive **Experience & Career** analysis enables managers to evaluate the current number of experienced employees remaining within each job role, supporting workforce planning, succession planning, and project staffing decisions.
""")

    st.info("""
**Note**

- Some reported attrition percentages are calculated from relatively small sample sizes within specific categories. These values should therefore be interpreted with appropriate caution.
- The Executive Summary highlights the major findings only. For detailed visualizations, confidence intervals, employee counts, and a deeper interpretation of each insight, please explore the corresponding pages of the dashboard.
""")