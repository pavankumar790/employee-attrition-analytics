from matplotlib.container import BarContainer
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

from utils.styles import load_css
from utils.charts import (
    finish_chart,
    add_bar_labels,
    PRIMARY_BLUE
)

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Compensation & Benefits Analysis",
    layout="wide",
    initial_sidebar_state="collapsed"
)

load_css()

st.title("Compensation & Benefits Analysis")

with st.expander(
    "📌 Compensation Variable Selection",
    expanded=False
    ):
    st.markdown("""
    ### Compensation-Related Variables

    - **MonthlyIncome** – Employee's monthly salary. This is the primary compensation variable used throughout this analysis.

    - **HourlyRate** – Administrative hourly pay rate. It does **not** represent the employee's actual hourly wage.

    - **DailyRate** – Administrative daily pay rate. It does **not** represent the employee's actual daily salary.

    - **MonthlyRate** – Administrative monthly compensation rate. The dataset does not provide a precise business definition for this variable.

    **Note:**  
    The dataset contains four compensation-related variables (`HourlyRate`, `DailyRate`, `MonthlyRate`, and `MonthlyIncome`). For this analysis, **MonthlyIncome** was selected because it directly represents employee salary and provides the most meaningful business insights. The remaining rate variables were excluded since their exact business definitions are not clearly documented in the dataset.
    """)

st.subheader("Salary analysis")

df = pd.read_csv("Palo Alto Networks.csv")
df_sal = df.copy()
df_sal['df_sal_cut'],lab = pd.qcut(df_sal['MonthlyIncome'],6,labels=["1009-2560","2560-3631","3631-4919","4929-6528","6528-10531","10531-19999"],retbins=True,precision=3)
dd = df_sal.groupby(['df_sal_cut','StockOptionLevel'])['Attrition'].agg(['mean','count']).reset_index()
dd_plot = dd.sort_values(['StockOptionLevel', 'df_sal_cut'])
da = df_sal.groupby(['df_sal_cut'])['Attrition'].agg(['mean','count']).reset_index()

container3 = st.container(border=True)
with container3:
    col1, col2 = st.columns(2)
    highest_attrition = da['mean'].idxmax()
    lowest_attrition = da['mean'].idxmin()
    highest_count = da['count'].idxmax()
    #sal group with highest attrition rate and count of employees in that group
    with col1:
        st.metric(
            label="Salary group with highest attrition rate",
            value=f"{da.loc[highest_attrition, 'df_sal_cut']} ({da.loc[highest_attrition, 'count']} employees)",
            delta=f"{da.loc[highest_attrition, 'mean']*100:.2f}%",
            delta_color="normal",
            help="Salary group with the highest attrition rate and count of employees in that group."
            )
    #sal group with lowest attrition rate and count of employees in that group
    with col2:  
        st.metric(
        label="Salary group with lowest attrition rate",
        value=f"{da.loc[lowest_attrition, 'df_sal_cut']} ({da.loc[lowest_attrition, 'count']} employees)",
        delta=f"{da.loc[lowest_attrition, 'mean']*100:.2f}%",
        delta_color="normal",
        help="Salary group with the lowest attrition rate and count of employees in that group."
        )
    
    fig, ax = plt.subplots(figsize=(12, 5))

    sns.barplot(
        data=da,
        x="df_sal_cut",
        y="mean",
        color="royalblue"
    )

    # Add count inside the bars and mean above the bars
    for bar, (_, row) in zip(ax.patches, da.iterrows()):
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
            color="white"
        )

    finish_chart(
                    fig,
                    ax,
                    title="Monthly Income and Attrition",
                    xlabel="Monthly Income Range",
                    ylabel="Attrition Rate"
                )

    plt.ylim(0, da["mean"].max() + 0.06)
    plt.tight_layout()
    st.pyplot(fig)

st.subheader("Stock option level analysis")
show_chart = st.toggle("Show Salary and Stock Option Level Chart")

container4 = st.container(border=True)
with container4:

    aa = df_sal.groupby('StockOptionLevel')['Attrition'].agg(['mean', "count"]).reset_index()
    col1, col2 = st.columns(2)
    highest_attrition = aa['mean'].idxmax()
    lowest_attrition = aa['mean'].idxmin()
    highest_count = aa['count'].idxmax()
    
    with col1:
        st.metric(
            #stock option level with highest attrition rate and count of employees in that level
            label="Stock option level with highest attrition rate",
            value=f"{aa.loc[highest_attrition, 'StockOptionLevel']} ({aa.loc[highest_attrition, 'count']} employees)",
            delta=f"{aa.loc[highest_attrition, 'mean']*100:.2f}%",
            delta_color="normal",
            help="Stock option level with the highest attrition rate and count of employees in that level."
            )
        #stock option level with lowest attrition rate and count of employees in that level
        st.metric(
            label="Stock option level with lowest attrition rate",
            value=f"{aa.loc[lowest_attrition, 'StockOptionLevel']} ({aa.loc[lowest_attrition, 'count']} employees)",
            delta=f"{aa.loc[lowest_attrition, 'mean']*100:.2f}%",
            delta_color="normal",
            help="Stock option level with the lowest attrition rate and count of employees in that level."
            )
        
    with col2:  
        
        fig, ax = plt.subplots(figsize=(8, 5))
        sns.barplot(
            data=aa.reset_index(),
            x="StockOptionLevel",
            y="mean",
            color=PRIMARY_BLUE
        )

        # Count inside, Mean above
        for bar, (_, row) in zip(ax.patches, aa.reset_index().iterrows()):
            # Count
            ax.text(
                bar.get_x() + bar.get_width()/2,
                bar.get_height()/2,
                f"{row['count']}",
                ha='center',
                va='center',
                color='white',
                fontsize=10,
                fontweight='bold'
            )

            # Mean
            ax.text(
                bar.get_x() + bar.get_width()/2,
                bar.get_height() + 0.005,
                f"{row['mean']:.2f}",
                ha='center',
                va='bottom',
                fontsize=10,
                fontweight='bold',
                color='white'
            )

        finish_chart(
                    fig,
                    ax,
                    title="Stock Option Level and Attrition",
                    xlabel="Stock Option Level",
                    ylabel="Attrition Rate"
                )


        plt.ylim(0, aa["mean"].max() + 0.08)
        st.pyplot(fig)



if show_chart:
    
    container2 = st.container(border=True)
    with container2:
        fig, ax = plt.subplots(figsize=(12, 5))
        palette = [
            "#0D47A1",  # Dark Blue
            "#1976D2",  # Primary Blue
            "#64B5F6",  # Light Blue
            "#BBDEFB"   # Very Light Blue
        ]

        sns.barplot(
            data=dd,
            x="df_sal_cut",
            y="mean",
            hue="StockOptionLevel",
            palette=palette
        )

        for bar, (_, row) in zip(ax.patches, dd_plot.iterrows()):
            # Count inside bar
            ax.text(
                bar.get_x() + bar.get_width()/2,
                bar.get_height()/2,
                f"{row['count']}",
                ha='center',
                va='center',
                color='white',
                fontsize=9,
                fontweight='bold'
            )

            # Mean above bar
            ax.text(
                bar.get_x() + bar.get_width()/2,
                bar.get_height() + 0.005,
                f"{row['mean']:.2f}",
                ha='center',
                va='bottom',
                fontsize=8,
                color='white',
                fontweight='bold'
            )
        finish_chart(
                        fig,
                        ax,
                        title="monthly Income and Stock Option Level Attrition",
                        xlabel="Monthly Income Range with Stock Option Levels",
                        ylabel="Attrition Rate"
                    )

        st.pyplot(fig)

