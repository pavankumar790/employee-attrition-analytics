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
    page_title="employee satisfaction and well-being analysis",
    #page_icon="assets/icon.png", 
    layout="wide",
    initial_sidebar_state="collapsed")

st.title("Analysis of Employee Satisfaction and Well-being")

page = st.segmented_control(
    "",
    [
        "Overall employee satisfaction & Job Involvement",
        "Attrition rate by employee satisfaction",
        "Overtime and attrition",
    ],
    default="Overall employee satisfaction & Job Involvement",
    width="stretch"
)

df = pd.read_csv("Palo Alto Networks.csv")

if page == "Overall employee satisfaction & Job Involvement":
    st.subheader("Overall employee satisfaction")
    
    JS = (df.groupby('JobSatisfaction').size() / len(df) * 100).reset_index()
    ES = (df.groupby('EnvironmentSatisfaction').size() / len(df) * 100).reset_index()
    WL = (df.groupby('WorkLifeBalance').size() / len(df) * 100).reset_index()
    RS = (df.groupby('RelationshipSatisfaction').size() / len(df) * 100).reset_index()
    d = {"JobSatisfaction" : ((JS[JS['JobSatisfaction']==3][0].item()) + (JS[JS['JobSatisfaction']==4][0].item())),
    "EnvironmentSatisfaction" : ((ES[ES['EnvironmentSatisfaction']==3][0].item()) + (ES[ES['EnvironmentSatisfaction']==4][0].item())),
    "WorkLifeBalance" : ((WL[WL['WorkLifeBalance']==3][0].item()) + (WL[WL['WorkLifeBalance']==4][0].item())),
    "RelationshipSatisfaction" : ((RS[RS['RelationshipSatisfaction']==3][0].item()) + (RS[RS['RelationshipSatisfaction']==4][0].item()))}
    
    container = st.container(border=True)
    with container:
        col1, col2 = st.columns(2)
        with col1:
            st.metric(
            label="Percentage of Employees with High Job Satisfaction",
            value=f"{d['JobSatisfaction']:.2f}%",
            )
            
            st.metric(
            label="Percentage of Employees with High Environment Satisfaction",
            value=f"{d['EnvironmentSatisfaction']:.2f}%",
            )
        with col2:
            st.metric(
            label="Percentage of Employees with High Work-Life Balance",
            value=f"{d['WorkLifeBalance']:.2f}%",
            )
            
            st.metric(
            label="Percentage of Employees with High Relationship Satisfaction",
            value=f"{d['RelationshipSatisfaction']:.2f}%",
            )
    st.subheader('JobInvolvement Analysis')
    container = st.container(border=True)
    
    JI = df.groupby('JobInvolvement')['Attrition'].agg(['mean', 'count']).reset_index()

    x= JI['mean'].idxmax()
    ji_max = JI.loc[x,'JobInvolvement'].item()
    ji_max_cnt = JI.loc[x,'count'].item()

    y = JI['mean'].idxmin()
    ji_min = JI.loc[y,'JobInvolvement'].item()
    ji_min_cnt = JI.loc[y,'count'].item()

    with container:
        col1, col2 = st.columns(2)
        with col1:
            st.metric(
            label="Job Involvement Level with Highest Attrition",
            value=ji_max,
            delta=ji_max_cnt
            )
            
            st.metric(
            label="Job Involvement Level with Lowest Attrition",
            value=ji_min,
            delta=ji_min_cnt
            )
        with col2:

            fig, ax = plt.subplots(figsize=(8,5))

            sns.barplot(
                data=JI,
                x='JobInvolvement',
                y='mean',
                color='#2563EB',
                errorbar=None,
                ax=ax
            )

            for bar, value in zip(ax.patches, JI['mean']):
                ax.text(
                    bar.get_x() + bar.get_width()/2,
                    bar.get_height() + 0.005,
                    f"{value:.1%}",
                    ha="center",
                    va="bottom",
                    color="white",
                    fontsize=10,
                    fontweight="bold"
                )

            for bar, cnt in zip(ax.patches, JI['count']):
                ax.text(
                    bar.get_x() + bar.get_width()/2,
                    bar.get_height()/2,
                    str(cnt),
                    ha='center',
                    va='center',
                    color='white',
                    fontsize=10,
                    fontweight='bold'
                )

            ax.yaxis.set_major_formatter(mtick.PercentFormatter(1))

            finish_chart(
                fig,
                ax,
                title="Attrition Rate by Job Involvement",
                xlabel="Job Involvement",
                ylabel="Attrition Rate"
            )

            st.pyplot(fig)

elif page == "Attrition rate by employee satisfaction":
    st.subheader("Attrition rate by employee satisfaction metrics")
    container1 = st.container(border=True)
    with container1:
            st.subheader("Attrition rate by job satisfaction")
            col1, col2 = st.columns(2)
            with col1:
                
                st.metric(
                label="Attrition rate for employees with high job satisfaction",
                value=f"{(df[df['JobSatisfaction']>=3]['Attrition'].value_counts(normalize=True)[1]*100):.2f}%",
                )
            with col2:
                st.metric(
                label="Attrition rate for employees with low job satisfaction",
                value=f"{(df[df['JobSatisfaction']<3]['Attrition'].value_counts(normalize=True)[1]*100):.2f}%",
                )
    container2 = st.container(border=True)
    with container2:
            st.subheader("Attrition rate by environment satisfaction")
            col1, col2 = st.columns(2)
            with col1:
                st.metric(
                label="Attrition rate for employees with high environment satisfaction",
                value=f"{(df[df['EnvironmentSatisfaction']>=3]['Attrition'].value_counts(normalize=True)[1]*100):.2f}%",
                )
            with col2:
                st.metric(
                label="Attrition rate for employees with low environment satisfaction",
                value=f"{(df[df['EnvironmentSatisfaction']<3]['Attrition'].value_counts(normalize=True)[1]*100):.2f}%",
                )
    container3 = st.container(border=True)
    with container3:
            st.subheader("Attrition rate by work-life balance")
            col1, col2 = st.columns(2)
            with col1:
                st.metric(
                label="Attrition rate for employees with high work-life balance",
                value=f"{(df[df['WorkLifeBalance']>=3]['Attrition'].value_counts(normalize=True)[1]*100):.2f}%",
                )
            with col2:
                st.metric(
                label="Attrition rate for employees with low work-life balance",
                value=f"{(df[df['WorkLifeBalance']<3]['Attrition'].value_counts(normalize=True)[1]*100):.2f}%",
                )

    container4 = st.container(border=True)
    with container4:
            st.subheader("Attrition rate by relationship satisfaction")
            col1, col2 = st.columns(2)
            with col1:           
                st.metric(
                label="Attrition rate for employees with high relationship satisfaction",
                value=f"{(df[df['RelationshipSatisfaction']>=3]['Attrition'].value_counts(normalize=True)[1]*100):.2f}%",
                )
            with col2:
                st.metric(
                label="Attrition rate for employees with low relationship satisfaction",
                value=f"{(df[df['RelationshipSatisfaction']<3]['Attrition'].value_counts(normalize=True)[1]*100):.2f}%",
                )
            
    container5 = st.container(border=True)
    with container5:
        sat = df.melt(
        id_vars='Attrition',
        value_vars=[
            'JobSatisfaction',
            'EnvironmentSatisfaction',
            'WorkLifeBalance',
            'RelationshipSatisfaction'
        ],
        var_name='Metric',
        value_name='Satisfaction'
        )
        sat = (
            sat.groupby(['Metric', 'Satisfaction'])['Attrition']
            .agg(['mean', 'count'])
            .reset_index()
        )
        fig, ax = plt.subplots(figsize=(10, 5))

        sns.barplot(
            data=sat,
            x="Satisfaction",
            y="mean",
            hue="Metric",
            errorbar=None,
            color=PRIMARY_BLUE,
            ax=ax
        )

        # Mean above & Count inside each bar
        for bar, (_, row) in zip(ax.patches, sat.iterrows()):
            h = bar.get_height()
            x = bar.get_x() + bar.get_width() / 2

            # Mean
            ax.text(
                x,
                h + 0.005,
                f"{h:.1%}",
                ha="center",
                va="bottom",
                fontsize=8,
                fontweight="bold",
                color="white"
            )

            # Count
            ax.text(
                x,
                h / 2,
                f"{row['count']}",
                ha="center",
                va="center",
                fontsize=8,
                color="white",
                fontweight="bold"
            )

        ax.set_title(
            "Attrition Rate by Employee Satisfaction Metrics",
            fontsize=15,
            fontweight="bold"
        )
        finish_chart(
                fig,
                ax,
                title="Attrition Rate by Employee Satisfaction Metrics",
                xlabel="Satisfaction Level",
                ylabel="Attrition Rate"
            )
        ax.yaxis.set_major_formatter(mtick.PercentFormatter(1.0))

        legend = ax.legend(
            title="Metric",
            frameon=False,
            loc="upper right"
        )
        # Legend title
        legend.get_title().set_color("white")

        # Legend labels
        for text in legend.get_texts():
            text.set_color("white")

        sns.despine()
        plt.tight_layout()
        st.pyplot(fig)

elif page=="Overtime and attrition":
    st.subheader("Overtime and attrition Analysis")
    x = (df.groupby('OverTime').size() / len(df) * 100).reset_index()
    y = (df.groupby('OverTime')['Attrition'].agg(['mean','count'])).reset_index()
    container1 =st.container(border=True)
    with container1:
        col1, col2 = st.columns(2)
        with col1:
            st.metric(
                label="Percentage of Employees working Overetime",
                value=f"{(x[x['OverTime']=='Yes'][0].item()):.2f}%",
                )
            
            st.metric(
                label="Attrition rate for employees working Overtime",
                value=f"{round(((y[y['OverTime']=='Yes']['mean'].item())*100),2):.2f}%",
                )
            
            st.metric(
                label="Attrition rate for employees not working Overtime",
                value=f"{round(((y[y['OverTime']=='No']['mean'].item())*100),2):.2f}%",
                )
            
        with col2:
            
            fig, ax = plt.subplots(figsize=(8, 5))
            sns.barplot(
                data=y,
                x="OverTime",
                y="mean",
                palette="dark:#2563EB",
                hue = 'OverTime',
                errorbar=None,
                ax=ax
            )

            # Mean above & Count inside
            for bar, (_, row) in zip(ax.patches, y.iterrows()):
                h = bar.get_height()
                x = bar.get_x() + bar.get_width() / 2

                # Mean
                ax.text(
                    x,
                    h + 0.005,
                    f"{h:.1%}",
                    ha="center",
                    va="bottom",
                    fontsize=10,
                    fontweight="bold",
                    color='white'
                )

                # Count
                ax.text(
                    x,
                    h / 2,
                    f"{row['count']}",
                    ha="center",
                    va="center",
                    fontsize=10,
                    color="white",
                    fontweight="bold"
                )

            ax.set_title(
                "Attrition Rate by Overtime Status",
                fontsize=15,
                fontweight="bold",
                color="white"
            )

            finish_chart(
                            fig,
                            ax,
                            title="Attrition Rate due to over time",
                            xlabel="Overtime",
                            ylabel="Attrition Rate"
                            )
            ax.yaxis.set_major_formatter(mtick.PercentFormatter(1.0))

            ax.tick_params(axis="x", colors="white")
            ax.tick_params(axis="y", colors="white")

            sns.despine()
            plt.tight_layout()

            st.pyplot(fig)
            