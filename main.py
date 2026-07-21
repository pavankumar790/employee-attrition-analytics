import streamlit as st
from utils.styles import load_css
import pandas as pd

load_css()

st.set_page_config(
    page_title="Employee Attrition Dashboard",
    #page_icon="assets/icon.png", 
    layout="wide",
    initial_sidebar_state="collapsed")

st.title("Analysis of Palo Alto Networks Attrition Data")
df = pd.read_csv("Palo Alto Networks.csv")
st.subheader('Over all Stats')
container = st.container(border=True)

with container:
        col1, col2 = st.columns(2)
        count = df['Age'].count().item()
        left_emp = df[df['Attrition']==1].count()['Age'].item()
        remaining_emp = count - left_emp
        attrition_rate = round(((df['Attrition'].mean().item())*100),2)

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