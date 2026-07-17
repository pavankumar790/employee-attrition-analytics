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
    page_title="Personal Attributes and Attrition Analysis",
    layout="wide",
    initial_sidebar_state="collapsed"
)

load_css()

st.title("Personal Attributes and Attrition Analysis")

page = st.segmented_control(
    "",
    [
        "Age and Attrition",
        "Gender and Marital Status Attrition",
        "Distance from Home and Attrition",
    ],
    default="Age and Attrition",
    width="stretch"
)

df = pd.read_csv("Palo Alto Networks.csv")

if page == "Age and Attrition":
    df_pa = df.copy()

    df_pa['agebins'] = pd.cut(df['Age'], bins = [0, 20, 40, 60, 100],
        labels = ["0-20", "21-40", "41-60", "61+"])
    
    a = df_pa.groupby("agebins")['Attrition'].agg(["mean", "count"]).reset_index()
    a['mean'] = round(a['mean'] * 100, 2)
    a=pd.DataFrame(a, columns=['agebins','mean','count'])

    col1, col2 = st.columns(2)


    with col1:
        #age grp with highest attrition rate and count of employees in that group
        st.metric(
        label="Age group with highest attrition rate and count of employees in that group",
        value=f"{a.loc[a['mean'].idxmax(), 'agebins']} ({a.loc[a['mean'].idxmax(), 'count']} employees)",
        delta=f"{a.loc[a['mean'].idxmax(), 'mean']:.2f}%",
        delta_color="normal",
        help="Age group with the highest attrition rate and count of employees in that group."
        )
        #age grp with lowest attrition rate and count of employees in that group
        st.metric(
        label="Age group with lowest attrition rate and count of employees in that group",
        value=f"{a.loc[a['mean'].idxmin(), 'agebins']} ({a.loc[a['mean'].idxmin(), 'count']} employees)",
        delta=f"{a.loc[a['mean'].idxmin(), 'mean']:.2f}%",
        delta_color="normal",
        help="Age group with the lowest attrition rate and count of employees in that group."
        )
        #age grp with highest count of employees and attrition rate in that group
        st.metric(
        label="Age group with highest count of employees and attrition rate in that group",
        value=f"{a.loc[a['count'].idxmax(), 'agebins']} ({a.loc[a['count'].idxmax(), 'count']} employees)",
        delta=f"{a.loc[a['count'].idxmax(), 'mean']:.2f}%",
        delta_color="normal",
        help="Age group with the highest count of employees and attrition rate in that group."
        )

    with col2:

        fig, ax = plt.subplots()

        sns.barplot(
            data=a,
            x="agebins",
            y="mean",
            color=PRIMARY_BLUE,
            ax=ax
        )

        add_bar_labels(ax)

        ax.bar_label(
        ax.containers[0],
        labels=a['count'],
        label_type='center',
        color='white',
        fontsize=11,
        fontweight='bold'
        )

        finish_chart(
            fig,
            ax,
            title="Age and Attrition",
            xlabel="Age Group",
            ylabel="Attrition rate (%)"
        )

        st.pyplot(fig)


elif page == "Gender and Marital Status Attrition":
    col1, col2 = st.columns(2)

    with col1:
        fig, ax = plt.subplots(figsize=(8,5))

        count11 = df.groupby('Gender')['Age'].count().tolist()

        sns.barplot(
            data=df,
            x='Gender',
            y='Attrition',
            errorbar=None,
            color=PRIMARY_BLUE,
            ax=ax
            )

        count_idx = 0

        for container in ax.containers:

            if isinstance(container, BarContainer):

                n = len(container)

                ax.bar_label(
                    container,
                    labels=count11[count_idx:count_idx+n],
                    label_type='center',
                    color='white',
                    fontsize=11,
                    fontweight='bold'
                )


                labels1 = [f"{bar.get_height()*100:.1f}%" for bar in container]
                ax.bar_label(
                    container,
                    labels=labels1,
                    fmt='%.2f',
                    padding=3,
                    fontsize=10,
                    color='white',
                    fontweight='bold'
                )

            count_idx += n
        finish_chart(
            fig,
            ax,
            title="Gender Attrition",
            xlabel="Gender",
            ylabel="Attrition rate (%)"
        )

        st.pyplot(fig)

    with col2:
        palette = sns.dark_palette(PRIMARY_BLUE, n_colors=3, reverse=True)
        fig, bx = plt.subplots(figsize=(8,5))

        sns.barplot(
            data=df,
            x='Gender',
            y='Attrition',
            hue='MaritalStatus',
            palette=palette,
            estimator='mean',
            errorbar=None,
            ax=bx
        )


        # Counts for each Gender-MaritalStatus combination
        counts = (df.groupby(['Gender','MaritalStatus'])['Attrition'].count().reset_index().sort_values('MaritalStatus',ascending=False).reset_index()['Attrition'].tolist())

        count_idx = 0

        for container in bx.containers:

            if isinstance(container, BarContainer):

                n = len(container)

                # Count inside bar
                bx.bar_label(
                container,
                    labels=counts[count_idx:count_idx+n],
                    label_type='center',
                    color='white',
                    fontsize=11,
                    fontweight='bold'
                )

                # Mean above bar
                labels1 = [f"{bar.get_height()*100:.1f}%" for bar in container]
                bx.bar_label(
                container,
                labels=labels1,
                fmt='%.2f',
                padding=3,
                fontsize=10,
                color='white',
                fontweight='bold'
            )

            count_idx += n

        finish_chart(
            fig,
            bx,
            title="Gender and Marital Status Attrition",
            xlabel="Gender",
            ylabel="Attrition rate (%)"
        )

        st.pyplot(fig)

elif page == "Distance from Home and Attrition":
    col1, col2 = st.columns(2)
    dist_df=df.copy()
    dist_df['distfromhmbins'] = pd.cut(df['DistanceFromHome'], bins = [0,3,6,9,15,20,29], labels = ["0-3", "3-6", "6-9", "9-15","15-20","20+"])

    dist_df_gb = dist_df.groupby('distfromhmbins')['Attrition'].agg(['mean','count'])

    with col1:
        fig, ax = plt.subplots(figsize=(8,5))
        sns.barplot(
            data=dist_df_gb,
            x='distfromhmbins',
            y='mean',
            errorbar=None,
            ax=ax,
            color=PRIMARY_BLUE
        )

        # Count inside bars
        ax.bar_label(
            ax.containers[0],
            labels=dist_df_gb['count'],
            label_type='center',
            color='white',
            fontsize=11,
            fontweight='bold'
        )

        # Mean (%) above bars
        ax.bar_label(
            ax.containers[0],
            labels=[f"{x*100:.1f}%" for x in dist_df_gb['mean']],
            padding=3,
            fontsize=10,
            color='white',
            fontweight='bold'
        )

        finish_chart(
                fig,
                ax,
                title="Distance from Home and Attrition",
                xlabel="Distance from Home in km",
                ylabel="Attrition rate (%)"
            )


        st.pyplot(fig)
    with col2:

        highest_attrition = dist_df_gb['mean'].idxmax()
        lowest_attrition = dist_df_gb['mean'].idxmin()
        highest_count = dist_df_gb['count'].idxmax()
        #disrtance grp with highest attrition rate and count of employees in that group
        st.metric(
        label="Distance group with highest attrition rate",
        value=f"{highest_attrition} ({dist_df_gb.loc[highest_attrition, 'count']} employees)",
        delta=f"{dist_df_gb.loc[highest_attrition, 'mean']*100:.2f}%",
        delta_color="normal",
        help="Distance group with the highest attrition rate and count of employees in that group."
        )
        #distance grp with lowest attrition rate and count of employees in that group
        st.metric(
        label="Distance group with lowest attrition rate",
        value=f"{lowest_attrition} ({dist_df_gb.loc[lowest_attrition, 'count']} employees)",
        delta=f"{dist_df_gb.loc[lowest_attrition, 'mean']*100:.2f}%",
        delta_color="normal",
        help="Distance group with the lowest attrition rate and count of employees in that group."
        )
        #distance grp with highest count of employees and attrition rate in that group
        st.metric(
        label="Distance group with highest employee count",
        value=f"{highest_count} ({dist_df_gb.loc[highest_count, 'count']} employees)",
        delta=f"{dist_df_gb.loc[highest_count, 'mean']*100:.2f}%",
        delta_color="normal",
        help="Distance group with the highest count of employees and attrition rate in that group."
        )