import streamlit as st
from matplotlib.container import BarContainer
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import matplotlib.ticker as mtick

from utils.styles import load_css
from utils.charts import (
    finish_chart,
    add_bar_labels,
    PRIMARY_BLUE
)

load_css()

st.set_page_config(
    page_title="Experience & Career Analysis",
    #page_icon="assets/icon.png", 
    layout="wide",
    initial_sidebar_state="collapsed")

st.title("Experience & Career Analysis")

page = st.segmented_control(
    "page",
    [
        "Experience",
        "Experience and Jobrole",
    ],
    default="Experience",
    width="stretch",
    label_visibility="collapsed"
)


if page == "Experience":
    with st.expander(
    "📌 Experience Variable Selection",
    expanded=False
    ):
        st.markdown("""
        ### Experience-Related Variables

        - **TotalWorkingYears** – Represents an employee's overall professional experience and helps identify attrition patterns across different career stages.

        - **YearsAtCompany** – Measures employee tenure within the organization and highlights early-tenure attrition trends.

        - **Education** – Explored during EDA but did not exhibit meaningful variation in attrition.

        - **JobLevel** – Showed trends largely explained by **MonthlyIncome**, providing limited additional insight.

        - **NumCompaniesWorked** – Did not reveal clear or actionable attrition patterns.

        - **YearsInCurrentRole** – Displayed trends very similar to **YearsAtCompany**, making it largely redundant.

        - **YearsSinceLastPromotion** – Did not demonstrate a strong or consistent relationship with attrition.

        **Note:**  
        Multiple experience-related variables were explored during the exploratory analysis. **TotalWorkingYears** and **YearsAtCompany** were selected because they provide the clearest and most actionable insights into employee experience and tenure. The remaining variables were excluded to avoid redundant visualizations and keep the dashboard focused on the most meaningful business findings.
        """)


    df = pd.read_csv("Palo Alto Networks.csv")
    df_exp = df.copy()
    df_exp['TotalWorkingYears_cut'],la = pd.qcut(df_exp['TotalWorkingYears'], 4,labels=['0-6','6-10','10-15','15-40'], retbins=True,precision=3)
    aaaa = df_exp.groupby('TotalWorkingYears_cut')['Attrition'].agg(['mean','count']).reset_index()
    df_exp['YearsAtCompany_cut'],la = pd.qcut(df_exp['YearsAtCompany'], 4,labels=['0-3','3-5','5-9','9-40'], retbins=True,precision=3)
    aaab = df_exp.groupby('YearsAtCompany_cut')['Attrition'].agg(['mean','count']).reset_index()

    st.subheader("Attrition Rate by Total Working Years")
    col1, col2 = st.columns(2)
    with col1:
        highest_attrition = aaaa['mean'].idxmax()
        lowest_attrition = aaaa['mean'].idxmin()
        highest_count = aaaa['count'].idxmax()
        #experience grp with highest attrition rate and count of employees in that group
        st.metric(
        label="experience group with highest attrition rate and count of employees in that group",
        value=f"{aaaa.loc[highest_attrition, 'TotalWorkingYears_cut']} ({aaaa.loc[highest_attrition, 'count']} employees)",
        delta=f"{aaaa.loc[highest_attrition, 'mean']*100:.2f}%",
        delta_color="normal",
        help="Experience group with the highest attrition rate and count of employees in that group."
        )
        #experience grp with lowest attrition rate and count of employees in that group
        st.metric(
        label="experience group with lowest attrition rate and count of employees in that group",
        value=f"{aaaa.loc[lowest_attrition, 'TotalWorkingYears_cut']} ({aaaa.loc[lowest_attrition, 'count']} employees)",
        delta=f"{aaaa.loc[lowest_attrition, 'mean']*100:.2f}%",
        delta_color="normal",
        help="Experience group with the lowest attrition rate and count of employees in that group."
        )
    with col2:
        fig, ax = plt.subplots(figsize=(10, 5))
        sns.barplot(
            data=aaaa,
            x="TotalWorkingYears_cut",
            y="mean",
            color=PRIMARY_BLUE
        )

        # Count inside, Mean above
        for bar, (_, row) in zip(ax.patches, aaaa.iterrows()):
            # Count inside
            ax.text(
                bar.get_x() + bar.get_width()/2,
                bar.get_height()/2,
                f"{row['count']}",
                ha="center",
                va="center",
                color="white",
                fontsize=10,
                fontweight="bold"
            )

            # Mean above
            ax.text(
                bar.get_x() + bar.get_width()/2,
                bar.get_height() + 0.005,
                f"{row['mean']:.2f}",
                ha="center",
                va="bottom",
                fontsize=10,
                fontweight="bold",
                color='white'
            )
        finish_chart(
                    fig,
                    ax,
                    title="Attrition Rate by Total Working Years",
                    xlabel="Total Working Years",
                    ylabel="Attrition Rate"
                )

        plt.ylim(0, aaaa["mean"].max() + 0.08)

        plt.tight_layout()
        st.pyplot(fig)
    st.subheader("Attrition Rate by Years at Company")
    col1, col2 = st.columns(2)
    with col1:
        highest_attrition = aaab['mean'].idxmax()
        lowest_attrition = aaab['mean'].idxmin()
        highest_count = aaab['count'].idxmax()
        #company experience grp with highest attrition rate and count of employees in that group
        st.metric(
        label="company experience group with highest attrition rate and count of employees in that group",
        value=f"{aaab.loc[highest_attrition, 'YearsAtCompany_cut']} ({aaab.loc[highest_attrition, 'count']} employees)",
        delta=f"{aaab.loc[highest_attrition, 'mean']*100:.2f}%",
        delta_color="normal",
        help="Company experience group with the highest attrition rate and count of employees in that group."
        )
        #company experience grp with lowest attrition rate and count of employees in that group
        st.metric(
        label="company experience group with lowest attrition rate and count of employees in that group",
        value=f"{aaab.loc[lowest_attrition, 'YearsAtCompany_cut']} ({aaab.loc[lowest_attrition, 'count']} employees)",
        delta=f"{aaab.loc[lowest_attrition, 'mean']*100:.2f}%",
        delta_color="normal",
        help="Company experience group with the lowest attrition rate and count of employees in that group."
        )
    with col2:
        fig,ax = plt.subplots(figsize=(10, 5))

        sns.barplot(
            data=aaab,
            x="YearsAtCompany_cut",
            y="mean",
            color=PRIMARY_BLUE
        )

        # Count inside, Mean above
        for bar, (_, row) in zip(ax.patches, aaab.iterrows()):
            # Count inside
            ax.text(
                bar.get_x() + bar.get_width()/2,
                bar.get_height()/2,
                f"{row['count']}",
                ha="center",
                va="center",
                color="white",
                fontsize=10,
                fontweight="bold"
            )

            # Mean above
            ax.text(
                bar.get_x() + bar.get_width()/2,
                bar.get_height() + 0.005,
                f"{row['mean']:.2f}",
                ha="center",
                va="bottom",
                fontsize=10,
                fontweight="bold",
                color='white'
            )
            finish_chart(
                fig,
                ax,
                title="Attrition Rate by Years at Company",
                xlabel="Years at Company",
                ylabel="Attrition Rate"
                )


        plt.ylim(0, aaab["mean"].max() + 0.08)

        plt.tight_layout()
        st.pyplot(fig)

    st.subheader("Attrition Rate by Job Level and Age")
    ag=df.copy()
    ag['agebins1'], l = pd.qcut(df['Age'],4, labels = ['18-30','30-36','36-43','43-60'], retbins=True)
    ag = ag.groupby(['JobLevel', 'agebins1'])['Attrition'].agg(['mean','count']).reset_index()
    ag = ag[ag['JobLevel']==1]

    with st.expander(
    "📌 Analysis Methodology",
    expanded=False
    ):
        st.markdown("""
        ### Job Level and Age Analysis

        This analysis focuses **only on Job Level 1 employees** because it contains sufficient observations across all age groups, enabling more reliable comparisons.

        - **Age Groups:** Employees were divided into **equal-frequency (quartile) age bins** using `qcut` to create balanced age segments for comparison.

        - **Employee Count:** The number displayed inside each bar represents the sample size for that age group, providing context for the reported attrition rate.

        **Note:**  
        Higher job levels contain relatively fewer employees in several age groups, making comparisons less reliable. Therefore, this analysis is limited to **Job Level 1**, where the sample sizes are large enough to support meaningful interpretation.
        """)
    col1, col2 = st.columns(2)
    with col1:
        highest_attrition = ag['mean'].idxmax()
        lowest_attrition = ag['mean'].idxmin()
        highest_count = ag['count'].idxmax()
        #job level 1 age group with highest attrition rate and count of employees in that group
        st.metric(
        label="job level 1 age group with highest attrition rate and count of employees in that group",
        value=f"{ag.loc[highest_attrition, 'agebins1']} ({ag.loc[highest_attrition, 'count']} employees)",
        delta=f"{ag.loc[highest_attrition, 'mean']*100:.2f}%",
        delta_color="normal",
        help="Job level 1 age group with the highest attrition rate and count of employees in that group."
        )
        #job level 1 age group with lowest attrition rate and count of employees in that group
        st.metric(
        label="job level 1 age group with lowest attrition rate and count of employees in that group",
        value=f"{ag.loc[lowest_attrition, 'agebins1']} ({ag.loc[lowest_attrition, 'count']} employees)",
        delta=f"{ag.loc[lowest_attrition, 'mean']*100:.2f}%",
        delta_color="normal",
        help="Job level 1 age group with the lowest attrition rate and count of employees in that group."
        )


    with col2:
        fig, ax = plt.subplots(figsize=(9, 5))

        sns.barplot(
            data=ag,
            x="agebins1",
            y="mean",
            color=PRIMARY_BLUE,
            errorbar=None,
            ax=ax
        )

        # Mean above bar & Count inside bar
        for bar, (_, row) in zip(ax.patches, ag.iterrows()):
            h = bar.get_height()
            x = bar.get_x() + bar.get_width()/2

            # Mean
            ax.text(
                x, h + 0.01,
                f"{h:.1%}",
                ha="center",
                va="bottom",
                fontsize=11,
                color="white",
                fontweight="bold"
            )

            # Count
            ax.text(
                x, h/2,
                f"{row['count']}",
                ha="center",
                va="center",
                fontsize=10,
                color="white",
                fontweight="bold"
            )

        ax.set_title(
            "Attrition Rate by Age Group (Job Level 1)",
            fontsize=15,
            fontweight="bold"
        )
        finish_chart(
                fig,
                ax,
                title="Attrition Rate by Age Group (Job Level 1)",
                xlabel="Age Group",
                ylabel="Attrition Rate"
                )

        ax.yaxis.set_major_formatter(mtick.PercentFormatter(1.0))

        sns.despine()
        plt.tight_layout()
        st.pyplot(fig)

elif page == "Experience and Jobrole":

    with st.expander("📖 About this Analysis"):

        st.markdown("""
            ### Purpose
            - Analyze attrition across different experience levels and job roles.
            - Identify both employees who left and employees who remain.
            - Support workforce planning by evaluating the availability of experienced employees.
            - Assist HR teams in resource allocation, succession planning, and hiring decisions.

            ### What this page provides
            - Experience-based analysis using **Years at Company** and **Years in Current Role**.
            - Interactive filters for **Experience Range** and **Job Role**.
            - Displays **Total Employees**, **Employees Left**, **Employees Remaining**, and **Attrition Rate**.
            - Helps identify roles where experienced talent is limited.
            - Supports planning for future projects by understanding the current workforce strength, not just employee attrition.
            """)

    df = pd.read_csv("Palo Alto Networks.csv")
    # Experience Measure
    exp_col = st.segmented_control(
        "Experience Measure",
        [
            "YearsAtCompany",
            "YearsInCurrentRole",
        ],
        default="YearsAtCompany",
        width="stretch",
    )

    # Experience Bin
    exp_bin = st.segmented_control(
        "Experience Range",
        [
            "0-5",
            "5-10",
            "10+",
        ],
        default="0-5",
        width="stretch",
    )

    # Job Role
    job_role = st.segmented_control(
        "Job Role",
        [
            "Sales Executive",
            "Research Scientist",
            "Laboratory Technician",
            "Manufacturing Director",
            "Healthcare Representative",
            "Manager",
            "Sales Representative",
            "Research Director",
            "Human Resources",
        ],
        default="Sales Executive",
        width="stretch",
    )

    # x =  'YearsAtCompany' or 'YearsInCurrentRole'
    # y = '0-5','5-10','10+'
    # z =  'Sales Executive','Research Scientist', 'Laboratory Technician','Manufacturing Director','Healthcare Representative','Manager','Sales Representative','Research Director','Human Resources'
    def jrex(x,y,z):
        jrex=df.copy()
        jrex['jrex1'] = pd.cut(jrex[x],bins=[0,5,10,18],labels = ['0-5','5-10','10+'])
        vvv = jrex[jrex['jrex1']==y]
        vvv = vvv.groupby('JobRole')['Attrition'].agg(['count','mean']).reset_index()
        vvv['ex'] = y
        vvv = vvv[vvv['JobRole']==z]
        vvv['left_emp'] = (vvv['count'] * vvv['mean']).round().astype(int)
        vvv['remaining_emp'] = vvv['count']-vvv['left_emp']
        vvv['mean'] = vvv['mean']*100
        return(vvv)

    # Call function
    result = jrex(exp_col, exp_bin, job_role)

    container = st.container(border=True)
    with container:
        col1, col2 = st.columns(2)
        count = result['count'].iloc[0] if len(result) else 0
        left_emp = result['left_emp'].iloc[0] if len(result) else 0
        remaining_emp = result['remaining_emp'].iloc[0] if len(result) else 0
        attrition_rate = result['mean'].iloc[0] if len(result) else 0

        with col1:
            st.metric(
                label="Total number of employees",
                value=f"{count}",
            )

            st.metric(
                label="Number of employees left",
                value=f"{left_emp}",
            )

        with col2:
            st.metric(
                label="Number of employees remaining",
                value=f"{remaining_emp}",
            )

            st.metric(
                label="Attrition of selected category",
                value=f"{attrition_rate:.2f}%",
            )