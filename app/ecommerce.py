import streamlit as st
import plotly.express as px
import pandas as pd
from pathlib import Path


def run():
    st.title("E-commerce Analytics")
    base = Path(__file__).resolve().parents[1]
    data_path = base / "datasets" / "ecommerce_sales_data (2).csv"
    try:
        df = pd.read_csv(data_path)
    except Exception as e:
        st.error(f"Failed to load dataset: {e}")
        return

    st.markdown("### Sales by Category")
    try:
        fig = px.bar(df, x="Category", y="Sales", color="Region", barmode="group")
        st.plotly_chart(fig, use_container_width=True)
    except Exception:
        st.info("Insufficient columns for Category/Sales chart.")

    st.markdown("### Sales & Profit Over Time")
    try:
        df['Order Date'] = pd.to_datetime(df['Order Date'])
        time_df = df.groupby(pd.Grouper(key='Order Date', freq='M')).sum().reset_index()
        fig2 = px.line(time_df, x='Order Date', y='Sales', title='Sales Over Time')
        st.plotly_chart(fig2, use_container_width=True)
    except Exception:
        st.info("Order Date or Sales not found or invalid.")

    st.markdown("### Sales vs Profit")
    try:
        fig3 = px.scatter(df, x='Sales', y='Profit', color='Category', hover_data=['Region'])
        st.plotly_chart(fig3, use_container_width=True)
    except Exception:
        st.info("Sales or Profit columns missing.")
import streamlit as st
import plotly.express as px
import pandas as pd
from pathlib import Path

def run():
    st.title("E-commerce Analytics")
    base = Path(__file__).resolve().parents[1]
    data_path = base / "datasets" / "ecommerce_sales_data (2).csv"
    try:
        df = pd.read_csv(data_path)
    except Exception as e:
        st.error(f"Failed to load dataset: {e}")
        return

    st.markdown("### Sales by Category")
    try:
        fig = px.bar(df, x="Category", y="Sales", color="Region", barmode="group")
        st.plotly_chart(fig, use_container_width=True)
    except Exception:
        st.info("Insufficient columns for Category/Sales chart.")

    st.markdown("### Sales & Profit Over Time")
    try:
        df['Order Date'] = pd.to_datetime(df['Order Date'])
        time_df = df.groupby(pd.Grouper(key='Order Date', freq='M')).sum().reset_index()
        fig2 = px.line(time_df, x='Order Date', y='Sales', title='Sales Over Time')
        st.plotly_chart(fig2, use_container_width=True)
    except Exception:
        st.info("Order Date or Sales not found or invalid.")

    st.markdown("### Sales vs Profit")
    try:
        fig3 = px.scatter(df, x='Sales', y='Profit', color='Category', hover_data=['Region'])
        st.plotly_chart(fig3, use_container_width=True)
    except Exception:
        st.info("Sales or Profit columns missing.")