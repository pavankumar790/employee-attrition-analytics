import streamlit as st
from matplotlib.container import BarContainer
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import numpy as np
import seaborn as sns
import pandas as pd

from utils.styles import load_css
from utils.charts import (
    finish_chart,
    add_bar_labels,
    PRIMARY_BLUE
)

load_css()

st.set_page_config(
    page_title="Job & Organization Analysis",
    #page_icon="assets/icon.png", 
    layout="wide",
    initial_sidebar_state="collapsed")

st.title("Job & Organization Analysis")

df = pd.read_csv("Palo Alto Networks.csv")

page = st.segmented_control(
    "",
    [
        "Job role and attrition",
        "Department and attrition",
        "Business travel and attrition",
        "Education field and attrition",
    ],
    default="Job role and attrition",
    width="stretch"
)

if page == "Job role and attrition":


    st.subheader("Attrition Rate by Job Role")
    jr = (
        df.groupby("JobRole")["Attrition"]
        .agg(["mean", "count"])
        .reset_index()
        .sort_values("mean", ascending=False)
    )
    container = st.container(border=True)

    with container:
        highest_attrition = jr['mean'].idxmax()
        lowest_attrition = jr['mean'].idxmin()
        highest_count = jr['count'].idxmax()
        #job role with highest attrition rate and count of employees in that role
        st.metric(
        label="job role with highest attrition rate and count of employees in that role",
        value=f"{jr.loc[highest_attrition, 'JobRole']} ({jr.loc[highest_attrition, 'count']} employees)",
        delta=f"{jr.loc[highest_attrition, 'mean']*100:.2f}%",
        delta_color="normal",
        help="Job role with the highest attrition rate and count of employees in that role."
        )
        #job role with lowest attrition rate and count of employees in that role
        st.metric(
        label="job role with lowest attrition rate and count of employees in that role",
        value=f"{jr.loc[lowest_attrition, 'JobRole']} ({jr.loc[lowest_attrition, 'count']} employees)",
        delta=f"{jr.loc[lowest_attrition, 'mean']*100:.2f}%",
        delta_color="normal",
        help="Job role with the lowest attrition rate and count of employees in that role."
        )

    fig, ax = plt.subplots(figsize=(22, 5))

    sns.barplot(
        data=jr,
        x="JobRole",
        y="mean",
        color=PRIMARY_BLUE,
        errorbar=None,
        ax=ax
    )

    # Mean above & Count inside
    for bar, (_, row) in zip(ax.patches, jr.iterrows()):
        h = bar.get_height()
        x = bar.get_x() + bar.get_width() / 2

        # Mean
        ax.text(
            x, h + 0.008,
            f"{h:.1%}",
            ha="center",
            va="bottom",
            fontsize=10,
            color="white",
            fontweight="bold"
        )

        # Count
        ax.text(
            x, h / 2,
            f"{row['count']}",
            ha="center",
            va="center",
            fontsize=10,
            color="white",
            fontweight="bold"
        )

    finish_chart(
                fig,
                ax,
                title="Attrition Rate by Job Role",
                xlabel="Job Role",
                ylabel="Attrition Rate"
            )
    st.pyplot(fig)

elif page == "Department and attrition":
    st.subheader("Department and Attrition")
    dep = (
    df.groupby("Department")["Attrition"]
      .agg(["mean", "count"])
      .reset_index()
      .sort_values("mean", ascending=False)
    )

    col1, col2 = st.columns([1, 2])

    with col1:

        container1 = st.container(border=True)

        with container1:
            highest_attrition = dep['mean'].idxmax()
            lowest_attrition = dep['mean'].idxmin()
            highest_count = dep['count'].idxmax()
            #department with highest attrition rate and count of employees in that department
            st.metric(
            label="department with highest attrition rate and count of employees in that department",
            value=f"{dep.loc[highest_attrition, 'Department']} ({dep.loc[highest_attrition, 'count']} employees)",
            delta=f"{dep.loc[highest_attrition, 'mean']*100:.2f}%",
            delta_color="normal",
            help="Department with the highest attrition rate and count of employees in that department."
            )
            #department with lowest attrition rate and count of employees in that department
            st.metric(
            label="department with lowest attrition rate and count of employees in that department",
            value=f"{dep.loc[lowest_attrition, 'Department']} ({dep.loc[lowest_attrition, 'count']} employees)",
            delta=f"{dep.loc[lowest_attrition, 'mean']*100:.2f}%",
            delta_color="normal",
            help="Department with the lowest attrition rate and count of employees in that department."
            )
    with col2:

        fig, ax = plt.subplots(figsize=(10, 5))

        sns.barplot(
            data=dep,
            x="Department",
            y="mean",
            color=PRIMARY_BLUE,
            errorbar=None,
            ax=ax
        )

        # Mean above & Count inside
        for bar, (_, row) in zip(ax.patches, dep.iterrows()):
            h = bar.get_height()
            x = bar.get_x() + bar.get_width() / 2

            # Mean
            ax.text(
                x, h + 0.005,
                f"{h:.1%}",
                ha="center",
                va="bottom",
                color="white",
                fontsize=10,
                fontweight="bold"
            )

            # Count
            ax.text(
                x, h / 2,
                f"{row['count']}",
                ha="center",
                va="center",
                fontsize=11,
                color="white",
                fontweight="bold"
            )

        ax.set_title(
            "Attrition Rate by Department",
            fontsize=15,
            fontweight="bold"
        )
        finish_chart(
                fig,
                ax,
                title="Attrition Rate by Department",
                xlabel="Department",
                ylabel="Attrition Rate"
                )
        ax.yaxis.set_major_formatter(mtick.PercentFormatter(1.0))

        sns.despine()
        plt.tight_layout()
        st.pyplot(fig)

elif page == "Business travel and attrition":
    st.subheader("Business Travel and Attrition")
    travel = (
    df.groupby("BusinessTravel")["Attrition"]
      .agg(["mean", "count"])
      .reset_index()
      .sort_values("mean", ascending=False)
)
    col1, col2 = st.columns([1, 2])
    with col1:
        container1 = st.container(border=True)
        with container1:
            highest_attrition = travel['mean'].idxmax()
            lowest_attrition = travel['mean'].idxmin()
            highest_count = travel['count'].idxmax()
            #business travel category with highest attrition rate and count of employees in that category
            st.metric(
            label="business travel category with highest attrition rate and count of employees in that category",
            value=f"{travel.loc[highest_attrition, 'BusinessTravel']} ({travel.loc[highest_attrition, 'count']} employees)",
            delta=f"{travel.loc[highest_attrition, 'mean']*100:.2f}%",
            delta_color="normal",
            help="Business travel category with the highest attrition rate and count of employees in that category."
            )
            #business travel category with lowest attrition rate and count of employees in that category
            st.metric(
            label="business travel category with lowest attrition rate and count of employees in that category",
            value=f"{travel.loc[lowest_attrition, 'BusinessTravel']} ({travel.loc[lowest_attrition, 'count']} employees)",
            delta=f"{travel.loc[lowest_attrition, 'mean']*100:.2f}%",
            delta_color="normal",
            help="Business travel category with the lowest attrition rate and count of employees in that category."
            )

    with col2:
        fig, ax = plt.subplots(figsize=(10, 5))

        sns.barplot(
            data=travel,
            x="BusinessTravel",
            y="mean",
            color=PRIMARY_BLUE,
            errorbar=None,
            ax=ax
        )

        # Mean above & Count inside
        for bar, (_, row) in zip(ax.patches, travel.iterrows()):
            h = bar.get_height()
            x = bar.get_x() + bar.get_width() / 2

            # Mean
            ax.text(
                x, h + 0.005,
                f"{h:.1%}",
                ha="center",
                va="bottom",
                fontsize=10,
                fontweight="bold",
                color='white'
            )

            # Count
            ax.text(
                x, h / 2,
                f"{row['count']}",
                ha="center",
                va="center",
                fontsize=11,
                color="white",
                fontweight="bold"
            )

        finish_chart(
                    fig,
                    ax,
                    title="Attrition Rate by Business Travel Category",
                    xlabel="Business Travel Category",
                    ylabel="Attrition Rate"
                    )

        ax.yaxis.set_major_formatter(mtick.PercentFormatter(1.0))

        sns.despine()
        plt.tight_layout()
        st.pyplot(fig)

elif page == "Education field and attrition":
    st.subheader("Education Field and Attrition")
    with st.expander(
    "📌 Education Field × Education Level Analysis",
    expanded=False):
        st.markdown("""
        ### Purpose

        This analysis explores whether the relationship between **education level** and **employee attrition** differs across various **education fields**.

        ### Methodology

        - Employees were grouped by **Education Field** and **Education Level**.
        - For each combination, the following were calculated:
            - **Attrition Rate**
            - **Employee Count**
            - **95% Confidence Interval (CI)**
        - To avoid drawing conclusions from statistically unstable groups, only combinations with:
            - **At least 30 employees**, and
            - **95% Confidence Interval ≤ ±12 percentage points**
        were included in the interpretation.

        ### How to Read the Chart

        - **Bar Height:** Attrition rate for each Education Field and Education Level.
        - **Percentage Above Bar:** Attrition rate.
        - **Number Inside Bar:** Employee count for that group.

        ### Key Findings

        - **Life Sciences:** Attrition remains relatively consistent across education levels, indicating education level has little influence on employee turnover within this field.

        - **Medical:** Attrition generally decreases as education level increases, suggesting higher educational attainment is associated with improved employee retention.

        - **Marketing:** Employees with Education Level 4 exhibit noticeably lower attrition than those at Education Level 3.

        - **Technical Degree:** A similar decline in attrition is observed from Education Level 3 to Education Level 4, indicating better retention among more highly educated employees.

        **Note:**
        These observations represent exploratory patterns within this synthetic dataset and should not be interpreted as causal relationships.
        """)
    fig, ax = plt.subplots(figsize=(12, 10))

    ed = df.groupby(['EducationField', 'Education'])['Attrition'].agg(['mean', 'count','std']).reset_index()
    ed['se'] = ed["std"] / np.sqrt(ed["count"])
    ed['ci95'] = 1.96 * ed["se"]
    ed['ci95'] = ed['ci95']*100
    ed1 = ed[(ed["ci95"] <= 12) & (ed['count']>30)]

    sns.barplot(
        data=ed1,
        x="EducationField",
        y="mean",
        hue="Education",
        palette="dark:#2563EB",
        errorbar=None,
        ax=ax
    )

    # Mean above & Count inside each bar
    for bar, (_, row) in zip(ax.patches, ed1.iterrows()):
        h = bar.get_height()
        x = bar.get_x() + bar.get_width() / 2

        # Mean
        ax.text(
            x, h + 0.008,
            f"{h:.1%}",
            ha="center",
            va="bottom",
            fontsize=9,
            fontweight="bold",
            color="white"
        )

        # Count
        ax.text(
            x, h / 2,
            f"{row['count']}",
            ha="center",
            va="center",
            fontsize=9,
            color="white",
            fontweight="bold"
        )

    

    ax.yaxis.set_major_formatter(mtick.PercentFormatter(1.0))

    ax.legend(
        title="Education Level",
        frameon=False,
        ncol=5,
        loc="upper right",
        bbox_to_anchor=(0.5, 1.12)
    )

    finish_chart(
                    fig,
                    ax,
                    title="Attrition Rate by Education Field and Education Level",
                    xlabel="Education Field & Education Level",
                    ylabel="Attrition Rate"
                    )

    sns.despine()
    ax.set_ylim(0, 0.30)
    plt.tight_layout()
    st.pyplot(fig)